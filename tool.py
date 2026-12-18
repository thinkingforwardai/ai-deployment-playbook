"""Generate a staged release plan and check evidence before a pilot moves into production."""
import argparse
import json
from pathlib import Path


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def valid(value):
    return isinstance(value, str) and bool(value.strip())


def require_fields(row, fields):
    if not isinstance(row, dict) or not all(valid(row.get(k)) for k in fields.split()):
        raise ValueError('Required text fields: ' + fields)


STAGES = {
    'scope': 'Document the allowed actions and baseline.',
    'access': 'Verify data rights and revocation.',
    'evaluation': 'Replay routine and exception cases.',
    'shadow': 'Compare results without affecting live decisions.',
    'recovery': 'Reconcile outstanding work after disabling the release.',
    'handover': 'Test the operator runbook with a second shift.',
    'approval': 'Record approval for this exact release.',
}


def assess(data):
    require_fields(data, 'workflow release owner stop fallback')
    checks = data.get('checks')
    if not isinstance(checks, dict) or set(checks) != set(STAGES):
        raise ValueError('Provide exactly the seven checks in example.json')
    lines = ['# ' + data['workflow'], '', 'Release · ' + data['release'],
             'Owner · ' + data['owner'], '', '## Release evidence', '']
    pending = []
    for key, prompt in STAGES.items():
        ref = checks[key]
        if ref is not None and not valid(ref):
            raise ValueError('Evidence must be a nonempty string or null')
        if not ref:
            pending.append(key)
        lines.append(f"- [{'x' if ref else ' '}] {prompt} — {ref or 'missing'}")
    lines += ['', '## Recovery', '', 'Stop when · ' + data['stop'],
              'Fallback · ' + data['fallback'], '',
              'HOLD · ' + ', '.join(pending) if pending else 'Evidence complete · confirm with owner']
    return '\n'.join(lines), not pending


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', nargs='?', default=Path(__file__).with_name('example.json'))
    parser.add_argument('--gate', action='store_true', help='Exit 1 when the checks fail')
    args = parser.parse_args()
    try:
        report, passed = assess(read(args.input))
    except (OSError, ValueError, TypeError) as error:
        parser.error(str(error))
    print(report)
    return int(args.gate and not passed)


if __name__ == '__main__':
    raise SystemExit(main())
