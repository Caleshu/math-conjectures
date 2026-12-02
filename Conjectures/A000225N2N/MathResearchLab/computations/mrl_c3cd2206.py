# MathResearchLab experiment c3cd2206-e2fb-4c87-b0c8-53d6749b6db6
# Recover the boundary rule from a serialized Lean syntax tree
# sha256(code) = cd8c2e7d217bcdd9cee82cfd2e32f587176904aa39075cefc211b0c2ed08a3ef
# parameters: {"seconds": 12, "max_directories": 12000, "max_traces": 4, "max_trace_bytes": 4000000}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os
from pathlib import Path
from time import monotonic

params = json.load(open(os.environ['MRL_PARAMS']))

# Lean Syntax JSON stores the original spelling in atom.val or ident.rawVal.
# Traverse syntax children only. Source-info and elaborator metadata can also
# mention identifiers, but those mentions are not part of the command.
def leaves(tree):
    stack = [tree]
    tokens = []
    while stack:
        item = stack.pop()
        if not isinstance(item, dict):
            continue
        if 'node' in item:
            stack.extend(reversed(item['node'].get('args', [])))
        elif 'atom' in item:
            tokens.append(item['atom']['val'])
        elif 'ident' in item:
            ident = item['ident']
            tokens.append(ident.get('rawVal') or ident['val'])
    return tokens


def split_definition(tokens):
    for i, token in enumerate(tokens[:-1]):
        if token in ('def', 'abbrev') and ':=' in tokens[i + 2:]:
            cut = tokens.index(':=', i + 2)
            return tokens[i + 1], tokens[i + 2:cut], tokens[cut + 1:]
    return None


def unwrap(tokens):
    # Remove a pair only when it encloses the entire expression.
    while len(tokens) >= 2 and tokens[0] == '(' and tokens[-1] == ')':
        depth = 0
        for i, token in enumerate(tokens):
            depth += (token == '(') - (token == ')')
            if depth <= 0:
                break
        if depth != 0 or i != len(tokens) - 1:
            break
        tokens = tokens[1:-1]
    return tokens


def one_nat_argument(signature):
    if len(signature) == 7 and signature[0] == '(' and signature[2] == ':' and signature[3] in ('ℕ', 'Nat') and signature[4:] == [')', ':', 'Prop']:
        return signature[1]
    return None


def familiar_test(body, argument):
    body = unwrap(body)
    if body == ['¬', 'Nat.Prime', argument]:
        return {'value_at_zero': True, 'author_support': 'proved_here', 'justification': 'Under standard natural-number semantics, every prime is at least $2$, so $0$ satisfies the displayed negated primality test.'}
    for order in (['1', '<', argument], [argument, '>', '1'], ['2', '≤', argument]):
        if body == order + ['∧', '¬', 'Nat.Prime', argument]:
            return {'value_at_zero': False, 'author_support': 'proved_here', 'justification': 'Under standard natural-number semantics, the first conjunct requires $0$ to be at least $2$.'}
    if len(body) > 4 and body[0] == '∃':
        a, b = body[1:3]
        if len({a, b, argument}) != 3:
            return None
        for binder in ([','], [':', 'ℕ', ','], [':', 'Nat', ',']):
            for factors in (['1', '<', a, '∧', '1', '<', b], [a, '>', '1', '∧', b, '>', '1']):
                for equality in ([argument, '=', a, '*', b], [a, '*', b, '=', argument]):
                    if body == ['∃', a, b] + binder + factors + ['∧'] + equality:
                        return {'value_at_zero': False, 'author_support': 'proved_here', 'justification': 'Under standard natural-number semantics, each factor is at least $2$, hence their product is at least $4$.'}
    return None


def inspect_commands(commands):
    definitions = []
    scopes = []
    for i, command in enumerate(commands):
        kind = command.get('node', {}).get('kind', '')
        if kind.endswith(('.namespace', '.section', '.end')):
            scopes.append({'command_index': i, 'tokens': leaves(command)})
        if kind != 'Lean.Parser.Command.declaration':
            continue
        tokens = leaves(command)
        parts = split_definition(tokens)
        if parts:
            name, signature, body = parts
            definitions.append({'command_index': i, 'name': name, 'signature': signature, 'body': body, 'tokens': tokens})
    targets = [d for d in definitions if d['name'].split('.')[-1] == 'AllComposite']
    selected = {d['command_index'] for d in targets}
    pending = list(targets)
    while pending:
        current = pending.pop()
        names = {t.split('.')[-1] for t in current['body']}
        for d in definitions:
            if d['command_index'] < current['command_index'] and d['command_index'] not in selected and d['name'].split('.')[-1] in names:
                selected.add(d['command_index'])
                pending.append(d)
    retained = [d for d in definitions if d['command_index'] in selected]
    for d in retained:
        arg = one_nat_argument(d['signature'])
        if arg is not None:
            match = familiar_test(d['body'], arg)
            if match is not None:
                d['conditional_certificate_for_this_definition_only'] = match
    return {'target_commands': [d['command_index'] for d in targets], 'scope_commands': scopes, 'definitions': retained}


# The two controls must yield opposite answers. A change of connective must
# also invalidate the negative certificate. Fixture commands never enter findings.
def fixture(words):
    return {'node': {'kind': 'Lean.Parser.Command.declaration', 'args': [{'atom': {'val': w}} for w in words.split()]}}

fixture_commands = [fixture('def Test ( t : ℕ ) : Prop := 1 < t ∧ ¬ Nat.Prime t'), fixture('def AllComposite ( m : ℕ ) : Prop := Test m')]
control = inspect_commands(fixture_commands)
assert control['target_commands'] == [1] and len(control['definitions']) == 2
assert control['definitions'][0]['conditional_certificate_for_this_definition_only']['value_at_zero'] is False
assert familiar_test(['¬', 'Nat.Prime', 't'], 't')['value_at_zero'] is True
assert familiar_test('1 < t ∨ ¬ Nat.Prime t'.split(), 't') is None
assert leaves({'ident': {'rawVal': 'Nat.Prime', 'val': 'ignored'}}) == ['Nat.Prime']

root = Path.cwd().resolve()
start = monotonic()
visited = 0
findings = []
skipped = []
stop_reason = None
for directory, dirs, files in os.walk(root, followlinks=False):
    dirs[:] = sorted(d for d in dirs if not (Path(directory) / d).is_symlink())
    if monotonic() - start >= params['seconds'] or visited >= params['max_directories']:
        stop_reason = 'directory or time limit'
        break
    visited += 1
    for filename in files:
        if filename.casefold() != 's_oeis_a000225.ast.json':
            continue
        path = Path(directory) / filename
        rel = str(path.relative_to(root))
        if len(findings) + len(skipped) >= params['max_traces']:
            stop_reason = 'trace limit'
            break
        try:
            if path.is_symlink() or not path.is_file() or path.stat().st_size > params['max_trace_bytes']:
                skipped.append({'path': rel, 'reason': 'symlink, nonregular file, or size limit'})
                continue
            with path.open(encoding='utf-8') as stream:
                data = json.load(stream)
            commands = data.get('commandASTs') if isinstance(data, dict) else None
            if not isinstance(commands, list):
                skipped.append({'path': rel, 'reason': 'unrecognized trace format'})
                continue
            findings.append({'path': rel, 'commands_in_trace': len(commands), **inspect_commands(commands)})
        except (OSError, ValueError, TypeError, KeyError, AttributeError, RecursionError) as err:
            skipped.append({'path': rel, 'reason': type(err).__name__})
    if stop_reason:
        break
count = sum(len(f['target_commands']) for f in findings)
summary = f'Recovered {count} AllComposite declaration command(s) from {len(findings)} readable matching trace(s).'
if count:
    summary += ' Inspect the scope, target quantifiers, candidate expression, and helper binding together. A certificate attached to a helper concerns that helper alone.'
else:
    summary += ' The search supplies no declaration-linked boundary verdict.'
with open('result.json', 'w') as stream:
    json.dump({'summary': summary, 'sanity_checks_passed': True, 'directories_visited': visited, 'limits': params, 'stop_reason': stop_reason, 'traces': findings, 'skipped': skipped}, stream, ensure_ascii=False)
