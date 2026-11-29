"""Small exact scalar evaluator for explicit compiler expressions, never SSA."""
from .provenance import (Value,Evaluation,Unknown,Location,Address,Reference,Read,
                        GuardedLocation,LocationAlternatives,location_alternatives,merge_source_conditions)


def condition_operand(evaluator, expression, origin):
    result=evaluator.evaluate(expression)
    if (isinstance(expression,dict) and expression.get('kind')in('param','decl') and
        expression.get('scalar_value')is True and expression.get('pointer_like')is False and
        isinstance(expression.get('integer_width_bits'),int) and isinstance(expression.get('integer_signed'),bool) and
        isinstance(result.term,Location)):
        canonical=expression.get('canonical_type','')
        site=expression.get('expr_id',origin)
        if canonical and site and not any(x in canonical for x in ('float','double','*','&')):
            loaded=evaluator.state.load(result.term,site,False)
            number=integer(loaded)
            if number is not None:
                number=converted(expression,number)
                loaded=Value(('literal',number))if number is not None else Unknown('unproved_condition_conversion',site)
            return Evaluation(loaded,result.reads+(Read(site,result.term),))
    return result

def integer(value):
    if not isinstance(value,Value)or value.pointer or value.target is not None:return None
    key=value.identity
    if not isinstance(key,tuple)or len(key)!=2 or key[0]!='literal':return None
    try:
        raw=key[1]
        if isinstance(raw,bool):return int(raw)
        if isinstance(raw,int):return raw if raw.bit_length()<=128 else None
        if isinstance(raw,str)and raw.lstrip('-').isdigit()and len(raw)<=40:return int(raw)
    except (TypeError,ValueError):pass
    return None

def converted(raw,number):
    if raw.get('integer_boolean')is True:return int(bool(number))
    width=raw.get('integer_width_bits');signed=raw.get('integer_signed')
    if not isinstance(width,int)or isinstance(width,bool)or not 0<width<=128 or not isinstance(signed,bool):return None
    if not signed:return number%(1<<width)
    return number if -(1<<(width-1))<=number<(1<<(width-1))else None

def evaluate(evaluator,raw):
    kind=raw.get('kind');origin=raw.get('expr_id','')
    if kind=='constant_expression':
        n=raw.get('constant_integer')
        if isinstance(n,str)and n.lstrip('-').isdigit():return Evaluation(Value(('literal',int(n))))
        if isinstance(n,int)and not isinstance(n,bool):return Evaluation(Value(('literal',n)))
        return Evaluation(Unknown('nonconstant_type_expression',origin))
    if kind=='statement_expression':
        if raw.get('effects_in_cfg')is not True:return Evaluation(Unknown('statement_expression_effects_missing',origin))
        # LocalState still requires actual dominating/unescaped definitions.
        # This does not evaluate or erase statements, calls or inline asm.
        return evaluator.evaluate(raw.get('result'))
    if kind=='conditional':
        condition=raw.get('condition',{})
        c=(condition_operand(evaluator,condition,origin) if evaluator.source_reference_extensions else evaluator.evaluate(condition));n=integer(c.term)
        if n is not None:
            branch=evaluator.evaluate(raw.get('true_value')if n else raw.get('false_value'))
            return Evaluation(branch.term,c.reads+branch.reads)
        a=evaluator.evaluate(raw.get('true_value'));b=evaluator.evaluate(raw.get('false_value'))
        if isinstance(a.term,(Value,Location,Address,Reference))and a.term==b.term and a.reads==b.reads:
            return Evaluation(a.term,c.reads+a.reads)
        token=c.term.identity if isinstance(c.term,Value)and not c.term.pointer and c.term.target is None else None
        if (evaluator.source_reference_extensions and raw.get('value_category')=='lvalue' and condition.get('integer_boolean')is True and
            condition.get('canonical_type')in('bool','_Bool') and isinstance(token,tuple)and token[:1]==('source_scalar',)):
            values=[]
            for result,polarity in ((a,True),(b,False)):
                term=result.term.location if isinstance(result.term,Reference)else result.term
                branches=term.alternatives if isinstance(term,LocationAlternatives)else (GuardedLocation(term),)if isinstance(term,Location)else ()
                if not branches:return Evaluation(Unknown('conditional_lvalue_origin_unknown',origin),c.reads)
                for branch in branches:
                    conditions=merge_source_conditions(branch.conditions,((token,polarity),))
                    if conditions is not None:values.append(GuardedLocation(branch.location,conditions))
            return Evaluation(location_alternatives(values),c.reads+a.reads+b.reads)
        return Evaluation(Unknown('conditional_alternatives_not_selected',origin),c.reads)
    if kind not in('binary_value','binary_condition','unary_condition'):return None
    if raw.get('assignment'):return Evaluation(Unknown('scalar_assignment_needs_cfg',origin))
    def operand(expression):
        result=evaluator.evaluate(expression)
        # The legacy condition exporter erases implicit L2R wrappers. Only
        # read an evidenced local integral cell in a condition context; never
        # load a pointer, reference, shared field, or arbitrary value spelling.
        if (kind in('binary_condition','unary_condition')and isinstance(expression,dict)and expression.get('kind')in('param','decl')and expression.get('scalar_value')is True and expression.get('pointer_like')is False and isinstance(expression.get('integer_width_bits'),int)and isinstance(expression.get('integer_signed'),bool)and isinstance(result.term,Location)):
            canonical=expression.get('canonical_type','')
            if canonical and not any(x in canonical for x in ('float','double','*','&')):
                site=expression.get('expr_id',origin)
                if site:
                    loaded=evaluator.state.load(result.term,site,False)
                    number=integer(loaded)
                    if number is not None:
                        number=converted(expression,number)
                        loaded=Value(('literal',number))if number is not None else Unknown('unproved_condition_conversion',site)
                    return Evaluation(loaded,result.reads+(Read(site,result.term),))
        return result
    left=operand(raw.get('operand')if kind=='unary_condition'else raw.get('left'));a=integer(left.term);op=raw.get('operator')
    if kind=='unary_condition':
        return Evaluation(Value(('literal',int(not a))),left.reads)if op=='!'and a is not None else Evaluation(Unknown('unknown_unary_condition',origin),left.reads)
    if op in('&&','||')and a is not None and ((op=='&&'and not a)or(op=='||'and a)):
        return Evaluation(Value(('literal',int(bool(a)))),left.reads)
    right=operand(raw.get('right'));b=integer(right.term);reads=left.reads+right.reads
    if a is None or b is None:return Evaluation(Unknown('nonconstant_scalar_operand',origin),reads)
    if kind=='binary_condition'and(a<0 or b<0):return Evaluation(Unknown('erased_condition_integer_conversion',origin),reads)
    predicates={'==':lambda:a==b,'!=':lambda:a!=b,'<':lambda:a<b,'<=':lambda:a<=b,'>':lambda:a>b,'>=':lambda:a>=b,'&&':lambda:bool(a)and bool(b),'||':lambda:bool(a)or bool(b)}
    if op in predicates:return Evaluation(Value(('literal',int(predicates[op]()))),reads)
    if kind=='binary_condition'and op in('&','|','^'):
        # Both known operands are nonnegative: usual integral promotions do
        # not change their values and these bitwise operations cannot overflow.
        n=(a&b)if op=='&'else(a|b)if op=='|'else(a^b)
        return Evaluation(Value(('literal',n)),reads)
    operations={'+':lambda:a+b,'-':lambda:a-b,'&':lambda:a&b,'|':lambda:a|b,'^':lambda:a^b}
    # No division, shift, signed overflow or implementation-defined conversion.
    if op in operations:
        n=converted(raw,operations[op]())
        if n is not None:return Evaluation(Value(('literal',n)),reads)
    return Evaluation(Unknown('unsupported_scalar_operation',origin),reads)
