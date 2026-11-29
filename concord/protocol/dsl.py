"""DSL grammar validation, independent of whether program selectors match.

The core syntax follows the paper. Protection is a declarative extension for
acquire/release API effects, not a global ordering edge between lock users.
"""
import json
import re
from dataclasses import dataclass, field
from typing import List, Dict, Optional


@dataclass
class Selector:
    kind: str
    name: str = ""
    args: List[str] = field(default_factory=list)
    inner: Optional['Selector'] = None


@dataclass
class Event:
    name: str
    selectors: List[Selector]
    within: str = ""


@dataclass
class Formula:
    op: str
    args: List = field(default_factory=list)


@dataclass
class Primitive:
    kind: str
    fields: Dict = field(default_factory=dict)


@dataclass
class Pattern:
    name: str
    topology: str = ""
    events: Dict[str, Event] = field(default_factory=dict)
    guards: List[Dict] = field(default_factory=list)
    check: Optional[Formula] = None


@dataclass
class Spec:
    topologies: Dict[str, List[Primitive]] = field(default_factory=dict)
    patterns: List[Pattern] = field(default_factory=list)


RELATIONS = {'lock_wait_cycle':4, 'both_after_last_ref_drop':2, 'continuous_exclusion': 3, 'overlapping_storage': 2, 'exists': 1, 'happens_before': 2, 'ordered': 2, 'joined': 2, 'may_concurrent': 2,
             'guarded_by': 2, 'bracketed_by': 3, 'not_between': 3, 'mutually_excluded': 2, 'same_activation': 2, 'dominates': 2, 'false_continues': 2, 'true_controls': 2, 'waits_until_false': 2, 'rechecks': 2}
CONSTRAINTS = {'same_obj', 'not_same_obj', 'equal', 'not_equal', 'contains', 'member_of'}


class DSLParseError(ValueError):
    pass


class Parser:
    TOKEN = re.compile(r'\s+|//[^\n]*|\#[^\n]*|/\*[\s\S]*?\*/|"(?:\\.|[^"\\])*"|->|::|[A-Za-z_$][A-Za-z_0-9$]*|[0-9]+|[{}();,:.\[\]*!&~]')

    def parse(self, text: str) -> Spec:
        self.tokens = []
        pos = 0
        while pos < len(text):
            match = self.TOKEN.match(text, pos)
            if not match:
                raise DSLParseError('Invalid DSL token at line %d: %r' % (text.count('\n', 0, pos)+1, text[pos:pos+30]))
            token = match.group()
            if not token.isspace() and not token.startswith(('//', '/*', '#')):
                self.tokens.append((token, text.count('\n', 0, pos)+1))
            pos = match.end()
        self.pos = 0
        spec = Spec()
        while self.peek():
            if self.take('topology'):
                name = self.ident(); self.expect('{'); primitives = []
                while not self.take('}'):
                    self.expect('primitive'); kind = self.ident()
                    if kind not in {'Fork', 'Dispatch', 'Join', 'Ordering', 'Protection'}:
                        self.fail('Unknown primitive '+kind)
                    self.expect('{'); fields = {}
                    while not self.take('}'):
                        key = self.ident(); self.expect(':')
                        if key in fields: self.fail('Duplicate primitive field '+key)
                        fields[key] = self.expression_until({';'}) if key in ('data_flow','handle_flow','mode') else self.selector()
                        self.expect(';')
                    allowed = {'Dispatch': {'trigger','target','data_flow'}, 'Fork': {'trigger','target','data_flow'}, 'Join': {'trigger','source','data_flow'},
                               'Ordering': {'pre','post'}, 'Protection': {'pre','post','data_flow','handle_flow','mode'}}[kind]
                    required = allowed if kind=='Dispatch' else allowed-{'data_flow','handle_flow','mode'}
                    if not required <= fields.keys() or not fields.keys() <= allowed:
                        self.fail('Invalid '+kind+' fields: '+str(sorted(fields)))
                    if kind in ('Fork','Dispatch') and fields['target'].kind!='entry':self.fail(kind+' target must use entry()')
                    if kind=='Join' and fields['source'].kind!='exit':self.fail('Join source must use exit()')
                    if 'mode' in fields and fields['mode'] not in ('"shared"','"exclusive"','"lease"'):
                        self.fail('Protection mode must be shared, exclusive, or lease')
                    primitives.append(Primitive(kind, fields))
                if name in spec.topologies: self.fail('Duplicate topology '+name)
                spec.topologies[name] = primitives
            elif self.take('pattern'):
                pattern = Pattern(self.ident()); self.expect('{')
                while not self.take('}'):
                    if self.take('use_topology'):
                        self.expect(':'); pattern.topology = self.ident(); self.expect(';')
                    elif self.take('event'):
                        name = self.ident(); self.expect('matches'); selectors = [self.selector()]
                        while self.take('or'):
                            self.expect('matches'); selectors.append(self.selector())
                        within = self.ident() if self.take('within') else ''
                        self.expect(';')
                        if name in pattern.events: self.fail('Duplicate event '+name)
                        pattern.events[name] = Event(name, selectors, within)
                    elif self.take('guard'):
                        name = self.ident(); self.expect('protects'); action = self.ident()
                        witness = self.ident() if self.take('when') else name
                        obj = self.expression_until({';'}) if self.take('on') else ''
                        self.expect(';'); pattern.guards.append(dict(name=name, action=action, witness=witness, object=obj))
                    elif self.take('check'):
                        if pattern.check is not None: self.fail('Duplicate check')
                        self.expect('{'); expressions = []
                        while not self.take('}'):
                            expressions.append(self.formula()); self.take(';')
                        if not expressions: self.fail('Empty check')
                        pattern.check = expressions[0] if len(expressions)==1 else Formula('and', expressions)
                    else: self.fail('Unexpected pattern declaration')
                if any(p.name==pattern.name for p in spec.patterns):self.fail('Duplicate pattern '+pattern.name)
                self.validate(pattern, spec); spec.patterns.append(pattern)
            else: self.fail('Expected topology or pattern')
        return spec

    def peek(self): return self.tokens[self.pos][0] if self.pos < len(self.tokens) else ''
    def take(self, token):
        if self.peek() != token: return False
        self.pos += 1; return True
    def expect(self, token):
        if not self.take(token): self.fail('Expected '+repr(token))
    def ident(self):
        token = self.peek()
        if not re.fullmatch(r'[A-Za-z_]\w*', token): self.fail('Expected identifier')
        self.pos += 1; return token
    def fail(self, message):
        line = self.tokens[min(self.pos, len(self.tokens)-1)][1] if self.tokens else 1
        raise DSLParseError('%s at DSL line %d, got %r' % (message, line, self.peek()))
    def expression_until(self, endings):
        tokens=[]; depth=0
        while self.peek() and (depth or self.peek() not in endings):
            token=self.peek(); self.pos+=1
            if token in ('(', '['):depth+=1
            if token in (')', ']'):depth-=1
            if depth<0:self.fail('Unbalanced expression')
            tokens.append(token)
        if not tokens:self.fail('Empty expression')
        return ''.join(tokens)
    def selector(self):
        kind=self.ident();self.expect('(')
        if kind=='ordinary':
            inner=self.selector();self.expect(')')
            if inner.kind not in ('typed','read','write','access','load','store'):self.fail('ordinary requires a storage access selector')
            return Selector('ordinary',inner=inner)
        if kind=='typed':
            token=self.peek()
            if not token.startswith('"'):self.fail('typed declaring record must be quoted')
            self.pos+=1;name=json.loads(token);self.expect(',');args=[]
            if self.peek().startswith('"'):
                args.append(self.peek());self.pos+=1;self.expect(',')
            inner=self.selector();self.expect(')')
            if not name or inner.kind not in ('read','write','access','load','store'):
                self.fail('typed requires a record and a storage access selector')
            if args and not json.loads(args[0]):self.fail('typed member glob must not be empty')
            return Selector('typed',name,args,inner)
        if kind=='result':
            inner=self.selector();self.expect(',');expression=self.expression_until({')'});self.expect(')')
            if inner.kind!='call':self.fail('result requires call')
            return Selector('result',args=[expression],inner=inner)
        if kind in ('condition','conjunct','initializer','assignment','switch_case'):
            args=[self.expression_until({',',')'})]
            while self.take(','):args.append(self.expression_until({',',')'}))
            self.expect(')')
            if len(args) not in ((2,3) if kind in ('condition','conjunct') else (2,)):self.fail('Invalid '+kind+' arity')
            return Selector(kind,args=args)
        if kind=='post':
            inner=self.selector();self.expect(')')
            if inner.kind!='call':self.fail('post requires call')
            return Selector('post',inner=inner)
        if kind not in {'lock_acquire','lock_request','call','entry','exit','read','write','access','destroy','load','store'}:self.fail('Unknown selector '+kind)
        if kind=='call':
            token=self.peek()
            if not token.startswith('"'):self.fail('call name must be quoted')
            self.pos+=1;name=json.loads(token);args=[]
            while self.take(','):args.append(self.expression_until({',',')'}))
            self.expect(')');return Selector(kind,name,args)
        if kind in ('entry','exit'):
            expression=self.expression_until({',',')'});args=[]
            while self.take(','):args.append(self.expression_until({',',')'}))
            self.expect(')');return Selector(kind,expression,args)
        expression=self.expression_until({')'});self.expect(')');return Selector(kind,expression)
    def formula(self, minimum=0):
        if self.take('not') or self.take('!') or self.take('unless'):
            left=Formula('not',[self.formula(3)])
        elif self.take('('):
            left=self.formula();self.expect(')')
        else:
            name=self.ident();self.expect('(');args=[]
            if self.peek()!=')':
                args.append(self.expression_until({',',')'}))
                while self.take(','):args.append(self.expression_until({',',')'}))
            self.expect(')')
            if name not in RELATIONS and name not in CONSTRAINTS:self.fail('Unknown predicate '+name)
            if len(args)!=(RELATIONS.get(name,2)):self.fail('Wrong predicate arity '+name)
            left=Formula(name,args)
        while self.peek() in ('and','or'):
            op=self.peek();prec=2 if op=='and' else 1
            if prec<minimum:break
            self.pos+=1;right=self.formula(prec+1);left=Formula(op,[left,right])
        return left
    def validate(self, pattern, spec):
        if pattern.topology and pattern.topology not in spec.topologies:self.fail('Unknown topology '+pattern.topology)
        if pattern.check is None:self.fail('Pattern needs check')
        for event in pattern.events.values():
            if event.within and event.within not in pattern.events:self.fail('Unknown within event '+event.within)
            if event.within and any(s.kind!='entry' for s in pattern.events[event.within].selectors):self.fail('within requires an entry/context event')
        def visit(formula):
            if formula.op in {'and','or','not'}:
                for child in formula.args:visit(child)
            elif formula.op in RELATIONS:
                for name in formula.args:
                    if name not in pattern.events:self.fail('Unknown event '+name)
        visit(pattern.check)
        for guard in pattern.guards:
            if guard['action'] not in pattern.events or guard['witness'] not in pattern.events:self.fail('Unknown guard event')
