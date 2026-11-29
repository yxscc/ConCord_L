"""Bounded, non-unifying callback-table provenance from native facts v2.

Initializer targets are MAY targets, never pointer equivalences.  A closed result
requires a constant-initialized const cell with no mutable/ref/volatile path and
no observed write/escape.  Missing bodies and unsupported origins stay unknown.
No CFG/path feasibility or row-key solving is claimed by this provider.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Resolution:
    targets: frozenset[str]
    unknown: bool
    provenance: list[dict]


@dataclass(frozen=True)
class _Cell:
    table: int
    path: tuple = ()
    pointer: bool = False


@dataclass
class _Origins:
    cells: set[_Cell] = field(default_factory=set)
    unknown: bool = False
    blocked: bool = False

    def merge(self, other):
        self.cells.update(other.cells)
        self.unknown |= other.unknown
        self.blocked |= other.blocked
        return self


def _events(function):
    for block in function.get('blocks', []):
        yield from block.get('events', [])


def _field(part):
    return ('field', part.get('canonical_id') or part.get('id') or part.get('name'))


def _path(slot):
    return tuple(('index', p.get('index')) if p.get('kind') == 'index' else _field(p)
                 for p in slot.get('path', []))


def _integer(expr):
    if not isinstance(expr, dict):
        return None
    if expr.get('kind') == 'cast' and expr.get('cast_kind') in ('NoOp', 'IntegralCast'):
        return _integer(expr.get('operand'))
    try:
        return int(expr['constant_integer'], 0)
    except (KeyError, TypeError, ValueError):
        return None


def _unwrapped(expr):
    while isinstance(expr, dict) and expr.get('kind') == 'cast' and expr.get('cast_kind') in (
            'LValueToRValue', 'NoOp', 'ArrayToPointerDecay'):
        expr = expr.get('operand')
    return expr


class CallbackTables:
    """Preindexes each TU once; per-call source traversal is budgeted.

    Raw function declarations/assignments only supply origins, never alias UF.
    Repeated/unknown cursor stores and loop steps widen the row to a may set.
    """
    MAX_DEPTH = 32
    MAX_SOURCES = 64

    def __init__(self, reports, functions, diagnostic=None):
        self.diagnostic = diagnostic
        self.tables = []
        self.by_decl = {}
        self.functions = {}
        self.sources = {}
        self.steps = set()
        self.modified = set()
        self.escaped = set()
        self.tu_aliases = {}
        self.rows = []
        self.stats = {'reports': 0, 'tables': 0, 'slots': 0, 'events_indexed': 0,
                      'resolutions': 0, 'origin_visits': 0}
        for ri, report in enumerate(reports):
            if report.get('facts_version', 1) < 2:
                continue
            self.stats['reports'] += 1
            source = report.get('source', '')
            root = report.get('source_root', '').rstrip('/\\')
            relative = source[len(root):].lstrip('/\\') if root and source.startswith(root + '/') else source
            tu = report.get('translation_unit') or relative or report.get('compiler_context', {}).get('translation_unit')
            self.tu_aliases[source] = tu
            for agg in report.get('aggregate_initializers', []):
                ti = len(self.tables)
                table_tu = agg.get('translation_unit') or tu
                self.tables.append((ri, table_tu, agg))
                rows = {}
                for slot in agg.get('slots', []):
                    rows.setdefault(_path(slot)[:-1], []).append(slot)
                self.rows.append(rows)
                self.by_decl.setdefault(agg.get('id'), []).append(ti)
                self.stats['slots'] += len(agg.get('slots', []))
            for function in report.get('functions', []):
                self._index_function(function, tu)
        # The graph may have chosen variants; index any additional raw functions
        # without replacing a native (function,TU) index with another profile.
        for function in (functions.values() if isinstance(functions, dict) else functions):
            if isinstance(function, dict):
                tu = function.get('translation_unit')
                if not any(k[0] == function.get('id') for k in self.functions):
                    self._index_function(function, tu)
        self.stats['tables'] = len(self.tables)
        self.visible_bodies = set(self.functions)
        self._index_effects()

    def _index_function(self, function, tu):
        key = (function.get('id'), function.get('translation_unit') or tu)
        if key in self.functions:
            return
        self.functions[key] = function
        defs = self.sources.setdefault(key, {})
        for event in _events(function):
            self.stats['events_indexed'] += 1
            assignments = event.get('bindings', []) if event.get('kind') == 'declare' else (
                [event] if event.get('kind') == 'assign' else [])
            for assignment in assignments:
                target = _unwrapped(assignment.get('target'))
                if isinstance(target, dict) and target.get('kind') in ('decl', 'param'):
                    defs.setdefault(target.get('id'), []).append(assignment.get('value'))
            if event.get('pointer_step'):
                resource = _unwrapped(event.get('resource'))
                if isinstance(resource, dict) and resource.get('id'):
                    self.steps.add((key, resource['id']))

    def _function_key(self, function_id, tu):
        tu = self.tu_aliases.get(tu, tu)
        if (function_id, tu) in self.functions:
            return (function_id, tu)
        matches = [key for key in self.functions if key[0] == function_id]
        return matches[0] if len(matches) == 1 else (function_id, tu)

    def _origin(self, expression, key, env, seen=frozenset(), depth=0):
        self.stats['origin_visits'] += 1
        if not isinstance(expression, dict) or depth > self.MAX_DEPTH:
            return _Origins(unknown=True)
        kind = expression.get('kind')
        rec = lambda value: self._origin(value, key, env, seen, depth + 1)
        if kind == 'cast':
            result = rec(expression.get('operand'))
            cast = expression.get('cast_kind', '').removeprefix('CK_')
            if cast == 'ArrayToPointerDecay':
                result.cells = {_Cell(c.table, c.path + (('index', 0),), True) for c in result.cells}
            elif cast not in ('LValueToRValue', 'NoOp'):
                result.unknown = result.blocked = True
            return result
        if kind in ('decl', 'param'):
            identity = expression.get('id')
            tables = self.by_decl.get(identity, [])
            if key[1]:
                tables = [t for t in tables if self.tables[t][1] == key[1]]
            if tables:
                return _Origins({_Cell(t) for t in tables}, unknown=len(tables) > 1)
            marker = (key, identity)
            if marker in seen:
                return _Origins(unknown=True)
            sources = self.sources.get(key, {}).get(identity, [])
            if not sources and isinstance(env.get(identity), dict):
                sources = [env[identity]]
            result = _Origins(unknown=not sources or len(sources) > self.MAX_SOURCES)
            for source in sources[:self.MAX_SOURCES]:
                # An uninitialized declaration is not an alternate runtime store.
                if not source or source.get('kind') in ('none', 'null'):
                    continue
                result.merge(self._origin(source, key, env, seen | {marker}, depth + 1))
            if (key, identity) in self.steps:
                result.cells = {_Cell(c.table, tuple((p[0], None) if p[0] == 'index' else p
                                                    for p in c.path), c.pointer) for c in result.cells}
            return result
        if kind == 'field':
            result = rec(expression.get('base'))
            result.cells = {_Cell(c.table, c.path + (_field(expression),), False) for c in result.cells}
            return result
        if kind == 'index':
            result = rec(expression.get('base'))
            index = _integer(expression.get('index'))
            cells = set()
            for c in result.cells:
                if c.pointer and c.path and c.path[-1][0] == 'index':
                    old = c.path[-1][1]
                    value = old + index if old is not None and index is not None else None
                    path = c.path[:-1] + (('index', value),)
                else:
                    path = c.path + (('index', index),)
                cells.add(_Cell(c.table, path, False))
            result.cells = cells
            return result
        if kind in ('address', 'deref', 'unary'):
            op = expression.get('op')
            result = rec(expression.get('base') or expression.get('operand'))
            if kind == 'address' or op == '&':
                result.cells = {_Cell(c.table, c.path, True) for c in result.cells}
            elif kind == 'deref' or op == '*':
                result.cells = {_Cell(c.table, c.path, False) for c in result.cells}
            else:
                result.unknown = result.blocked = True
            return result
        # No cast erasure, signature fallback, type-only matching or return alias
        # invention for an expression that has no demonstrated table provenance.
        return _Origins(unknown=True)

    def _index_effects(self):
        for key, function in self.functions.items():
            for event in _events(function):
                if event.get('mode') in ('write', 'readwrite'):
                    resource = event.get('resource') or event.get('target')
                    leaf = _unwrapped(resource)
                    # Updating the cursor slot (p=..., ++p) does not mutate the
                    # aggregate it points into; a field/index/deref store does.
                    if not isinstance(leaf, dict) or leaf.get('kind') not in ('decl', 'param') or leaf.get('id') in self.by_decl:
                        origins = self._origin(resource, key, {})
                        self.modified.update(c.table for c in origins.cells)
                if event.get('kind') == 'call':
                    for arg in event.get('args', []):
                        # Scalar loads of a row tag are not address escape.
                        if isinstance(arg, dict) and (arg.get('pointer_like') or '*' in arg.get('type', '') or arg.get('kind') == 'address'):
                            self.escaped.update(c.table for c in self._origin(arg, key, {}).cells)

    @staticmethod
    def _matches(request, actual):
        return len(request) == len(actual) and all(
            a[0] == b[0] and (a[1] is None or a[1] == b[1]) for a, b in zip(request, actual))

    @staticmethod
    def _stable(agg, slot):
        return (agg.get('is_const') is True and agg.get('is_constant_initialization') is True
                and not agg.get('is_volatile') and not slot.get('is_reference')
                and not slot.get('is_volatile') and all(not any(p.get(x) for x in
                    ('is_mutable', 'is_reference', 'is_volatile')) for p in slot.get('path', [])))

    def resolve(self, callee_expression, env, activation, function_id=None, callsite=None):
        env = env or {}
        if env.get('_facts_version', 2) < 2:
            return None
        key = self._function_key(function_id, env.get('_translation_unit'))
        origins = self._origin(callee_expression, key, env)
        if not origins.cells:
            return None
        self.stats['resolutions'] += 1
        targets, provenance = set(), []
        unknown = origins.unknown or origins.blocked
        for origin in sorted(origins.cells, key=lambda x: (x.table, repr(x.path))):
            ri, tu, agg = self.tables[origin.table]
            matched = [s for s in agg.get('slots', []) if self._matches(origin.path, _path(s))]
            if not matched or agg.get('complete') is not True:
                unknown = True
            for slot in matched:
                state = slot.get('target_state', 'unknown')
                stable = self._stable(agg, slot) and origin.table not in self.modified and origin.table not in self.escaped
                target = slot.get('value', {}).get('id') if state == 'function' else None
                if target and not origins.blocked:
                    targets.add(target)
                body_visible = (target, tu) in self.visible_bodies
                unknown |= not stable or state != 'function' or not body_visible or origins.blocked
                provenance.append({'kind': 'aggregate_callback_cell', 'report': ri,
                    'translation_unit': tu, 'aggregate_id': agg.get('id'),
                    'receiver': agg.get('receiver'), 'path': slot.get('path'),
                    'row_cells': self.rows[origin.table].get(_path(slot)[:-1], []),
                    'target_state': state, 'target': target, 'cell_stable': stable,
                    'body_visible': body_visible, 'initial_value_only': not stable,
                    'activation': activation, 'callsite': callsite})
        if unknown and self.diagnostic:
            self.diagnostic('graph', 'callback_table_unknown_remainder',
                            'Callback-table provenance has a local unknown remainder; known targets stay separate.', callsite)
        return Resolution(frozenset(targets), bool(unknown), provenance)
