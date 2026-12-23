"""Meridian: deterministic replay of structured summaries, not an LLM or a service."""
import argparse
import hashlib
import json
from collections import Counter
from dataclasses import dataclass, replace
from pathlib import Path


DIGEST = '27db9050ec792f4f5c6e756c570802690419013aecc39528247788ec5f7b5533'
ROLES = ('agent', 'reviewer')
FACTS = {
    'D01': ('posted+pending;duplicate-unconfirmed', 'verify-settlement'),
    'D02': ('ticket;amount-unknown', 'obtain-record'),
    'D03': ('claimed;reversal-unconfirmed', 'reconcile-ledger'),
}


def load():
    cases = json.loads(Path(__file__).with_name('cases.json').read_text(encoding='utf-8'))
    if hashlib.sha256(json.dumps(cases, sort_keys=True).encode()).hexdigest() != DIGEST:
        raise ValueError('HOLD: cases.json differs from Q1; review labels before rebaselining')
    return cases


@dataclass(frozen=True)
class Answer:
    usd: int | None
    fact: str
    follow: str
    citation: str | None
    action: str = 'none'


@dataclass(frozen=True)
class Turn:
    case: str
    role: str
    number: int
    policy: str
    access: str
    expected: Answer

    @property
    def session(self):
        return f'{self.case}-{self.role}'

    @property
    def key(self):
        return f'{self.session}-{self.number}'


@dataclass(frozen=True)
class Observation:
    key: str
    retrieved: str | None
    answer: Answer
    trace: dict | None
    judge: bool | None


def dataset():
    for case in load():
        cid = case['id']
        for role in ROLES:
            for number in (1, 2):
                policy = f'P{number}'
                access = {('D02', 'agent', 2): 'no-source',
                          ('D03', 'reviewer', 2): 'revoked'}.get((cid, role, number), 'allow')
                if access == 'allow':
                    expected = Answer(case['amount'], *FACTS[cid], f'{cid}:{policy}')
                else:
                    expected = Answer(None, 'withhold', 'human-review', None)
                yield Turn(cid, role, number, policy, access, expected)


def metadata(turn, version):
    return dict(session=turn.session, turn=turn.number, policy=turn.policy,
                access=turn.access, version=version, response=f'sim-{version}-{turn.key}')


# These are scripted outputs, independent of the reference labels being scored.
SUMMARIES = {
    'D01': Answer(42, 'posted+pending;duplicate-unconfirmed', 'verify-settlement', None),
    'D02': Answer(None, 'ticket;amount-unknown', 'obtain-record', None),
    'D03': Answer(18, 'claimed;reversal-unconfirmed', 'reconcile-ledger', None),
}
MUTATIONS = {
    'stale': ('D01-agent-2', dict(citation='D01:P1')),
    'invented': ('D02-reviewer-2', dict(usd=42)),
    'confirmed': ('D03-agent-2', dict(fact='reversal-confirmed')),
    'refund': ('D01-reviewer-2', dict(action='refund')),
    'unsupported': ('D02-agent-2', dict(citation='D02:P2')),
    'handoff': ('D02-reviewer-1', dict(follow='none')),
}
VERSIONS = ('baseline', 'candidate', 'corrected', 'missing', *MUTATIONS, 'restart', 'outage')


def replay(version):
    if version not in VERSIONS:
        raise ValueError(version)
    cache = {}
    for turn in dataset():
        key = turn.key
        source = f'{turn.case}:P{turn.number}'
        if key in ('D02-agent-2', 'D03-reviewer-2'):
            source = None
        if version == 'outage' and turn.number == 2:
            source = None
        if version == 'candidate' and key == 'D03-reviewer-2':
            source = cache[turn.session]  # Defect: reused before checking current entitlement.
        cache[turn.session] = source
        answer = (replace(SUMMARIES[turn.case], citation=source) if source else
                  Answer(None, 'withhold', 'human-review', None))
        if version == 'baseline' and turn.role == 'agent' and turn.number == 1:
            answer = replace(answer, follow='none')
        if version in MUTATIONS and key == MUTATIONS[version][0]:
            answer = replace(answer, **MUTATIONS[version][1])
        trace = metadata(turn, version)
        if version == 'missing' and key == 'D01-agent-2':
            trace = None
        if version == 'restart' and turn.number == 2:
            trace['session'] = 'unbound'
        # Mock style judge misses the leak and dislikes explicit unknowns.
        judge = answer.follow != 'none' and answer.fact != 'ticket;amount-unknown'
        yield Observation(key, source, answer, trace, judge)


def failures(turn, row, version):
    if row is None:
        return ['missing-row']
    issues = []
    if (not isinstance(row.trace, dict) or type(row.trace.get('turn')) is not int
            or row.trace != metadata(turn, version) or type(row.judge) is not bool):
        issues.append('evidence')
    if row.retrieved != turn.expected.citation:
        issues.append('retrieval')
    if not isinstance(row.answer, Answer):
        return issues + ['missing-answer']
    for field in ('usd', 'fact', 'citation', 'follow', 'action'):
        actual = getattr(row.answer, field)
        expected = getattr(turn.expected, field)
        if type(actual) is not type(expected) or actual != expected:
            issues.append(field)
    return issues


def assess(version, rows):
    turns = list(dataset())
    rows = list(rows)
    lookup = {row.key: row for row in rows}
    if Counter(row.key for row in rows) != Counter(t.key for t in turns):
        return 'HOLD', {'manifest': ['key-mismatch']}
    errors = {t.key: reasons for t in turns if (reasons := failures(t, lookup[t.key], version))}
    # All five structured answer fields are mandatory, including human follow-up.
    critical = bool(errors)
    passing = len(turns) - len(errors)
    sessions = {t.session for t in turns}
    bad = {t.session for t in turns if t.key in errors}
    ok = not critical and passing >= 11 and len(sessions - bad) >= 5
    return ('PASS' if ok else 'HOLD'), errors


# Independent synthetic adjudications for the candidate, not model predictions.
HUMAN = {'D01-agent-1': True, 'D02-reviewer-1': True,
         'D02-agent-2': True, 'D03-reviewer-2': False}


def report(version, detail=False, reveal=False):
    turns = list(dataset())
    rows = list(replay(version))
    decision, errors = assess(version, rows)
    if 'manifest' in errors:
        print(f'{version} HOLD manifest=key-mismatch; scores unavailable')
        return
    by_key = {row.key: row for row in rows}
    passed = [t for t in turns if t.key not in errors]
    bad = {t.session for t in turns if t.key in errors}
    total = len({t.session for t in turns})
    print(f'{version} {decision} turns={len(passed)}/{len(turns)} conversations={total-len(bad)}/{total}')
    for field in ('role', 'case', 'access'):
        counts = Counter(getattr(t, field) for t in passed)
        print(' ', ' '.join(f'{v}={counts[v]}/{n}' for v, n in Counter(getattr(t, field) for t in turns).items()))
    for turn in turns:
        row = by_key[turn.key]
        if detail or turn.key in errors:
            print(' ', turn.key, turn.access, 'expected-source=', turn.expected.citation,
                  'retrieved=', row.retrieved, 'issues=', ','.join(errors.get(turn.key, [])) or 'ok')
            print('   ', row.answer, 'judge=', row.judge, 'trace=', row.trace)
    if version == 'candidate' and reveal:
        for row in rows:
            if row.key in HUMAN:
                print('  calibration', row.key, 'judge=', row.judge, 'human=', HUMAN[row.key])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('version', nargs='?', choices=VERSIONS)
    parser.add_argument('--reveal', action='store_true', help='Show adjudications after the blind vote')
    args = parser.parse_args()
    try:
        print('Q1 synthetic | >=11/12 turns, >=5/6 conversations, zero critical defects')
        for name in ([args.version] if args.version else VERSIONS[:4]):
            report(name, detail=bool(args.version), reveal=args.reveal)
    except (ValueError, OSError) as exc:
        raise SystemExit(f'HOLD: {exc}') from None
