"""Meridian: deterministic offline cost replay. Integer micro-USD, not Azure prices."""

import argparse
import json
from dataclasses import dataclass, replace
from math import ceil
from pathlib import Path

CASES = {c['id']: c for c in json.loads(Path(__file__).with_name('cases.json').read_text(encoding='utf-8'))}
DEADLINE = 2000
LOOKUP = 200  # One lookup per case, reused across retries.
RATES = {'standard': (4, 1, 12), 'small': (2, 1, 4)}
DECISION = 'Microsoft-Decision-1.1'


@dataclass(frozen=True)
class Attempt:
    case: str
    status: int
    ms: int  # Incremental wall time including any queue and backoff.
    inputs: int
    cached: int
    outputs: int
    amount: int | None = None
    follow_up: str = ''
    model: str = 'standard'

    def charge(self):
        if not 0 <= self.cached <= self.inputs or min(self.ms, self.outputs) < 0:
            raise ValueError('Invalid token or time evidence')
        fresh, hit, output = RATES[self.model]
        return (self.inputs - self.cached) * fresh + self.cached * hit + self.outputs * output


BASE = (
    Attempt('D01', 200, 900, 1000, 400, 100, 42, 'Verify settlement of the pending item; a duplicate is not confirmed.'),
    Attempt('D02', 429, 300, 0, 0, 0),
    Attempt('D02', 200, 1500, 800, 400, 100, None, 'Obtain the transaction record; amount unknown.'),
    Attempt('D03', 200, 1300, 1200, 400, 100, 18, 'Reconcile the ledger; the reversal is unconfirmed.'),
)
VARIANTS = ('baseline', 'cold', 'trim', 'route', 'invented', 'paid-retry', 'burst', 'all-late')


def fixture(name):
    if name not in VARIANTS:
        raise ValueError(name)
    for row in BASE:
        if name == 'paid-retry' and row.status == 429:
            yield replace(row, status=503, inputs=400)
            continue
        if row.status == 200:
            if name == 'cold':
                row = replace(row, cached=0)
            elif name == 'trim':
                row = replace(row, inputs=row.inputs - 200)
            elif name in ('route', 'invented') and row.case == 'D02':
                row = replace(row, model='small', amount=0 if name == 'invented' else None)
            elif name == 'all-late' or (name == 'burst' and row.case == 'D02'):
                row = replace(row, ms=row.ms + 1200)
        yield row


def p95(values):
    ordered = sorted(values)
    return ordered[ceil(0.95 * len(ordered)) - 1] if ordered else None


def replay(rows, deadline=DEADLINE):
    rows = tuple(rows)
    if any(r.case not in CASES for r in rows):
        raise ValueError('Unknown case')
    ledger = {}
    for key, expected in CASES.items():
        attempts = [r for r in rows if r.case == key]
        if not attempts:
            ledger[key] = ('missing', None)
            continue
        last = attempts[-1]
        elapsed = sum(r.ms for r in attempts)
        if last.status != 200:
            outcome = 'failed'
        elif (last.amount, last.follow_up) != (expected['amount'], expected['check']):
            outcome = 'wrong'
        else:
            outcome = 'on-time' if elapsed <= deadline else 'late'
        ledger[key] = (outcome, elapsed)
    completed = [ms for _, ms in ledger.values() if ms is not None]
    good = sum(result == 'on-time' for result, _ in ledger.values())
    tokens = sum(r.charge() for r in rows)
    total = tokens + len(completed) * LOOKUP
    return dict(ledger=ledger, attempts=len(rows), throttles=sum(r.status == 429 for r in rows),
                p95=p95(completed), good=good, tokens_cost=tokens, total=total,
                unit=total / good if good else None,
                gate='PASS' if good and good == len(CASES) else 'HOLD')


def eligibility(task, *, region=False, policy=False, evaluation=False):
    if task != 'structured-routing':
        return 'HOLD: outside routing scope'
    missing = [name for name, ok in [('region', region), ('policy', policy), ('evaluation', evaluation)] if not ok]
    return 'HOLD: missing ' + ', '.join(missing) if missing else 'eligible for routing trial only'


def capacity(sets, *, spill_limit=300, batch_hours=20, deadline_hours=30):
    """One hour of submissions; each set represents three new cases with the baseline mix."""
    if min(sets, spill_limit, batch_hours, deadline_hours) < 0:
        raise ValueError('Negative demand, capacity or time')
    baseline = replay(BASE)
    model = baseline['tokens_cost']
    other = baseline['total'] - model
    served = min(sets, 1200)
    spill = min(sets - served, spill_limit)
    covered = served + spill
    return dict(payg=sets * (model + other), ptu=9_000_000 + covered * other + spill * model,
                spill=spill, queued=sets - covered, batch=sets * (model // 2 + other),
                ptu_gate='HOLD' if covered < sets else 'fits volume',
                batch_gate='fits deadline' if batch_hours <= deadline_hours else 'HOLD')


def money(micro):
    return 'undefined' if micro is None else f'${micro / 1_000_000:.6f}'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scenario', choices=VARIANTS)
    parser.add_argument('--deadline', type=int, default=DEADLINE, help='Case deadline in ms')
    parser.add_argument('--sets', type=int, help='Three-case sets submitted in one hour')
    parser.add_argument('--spill', type=int, default=300)
    parser.add_argument('--batch-hours', type=int, default=20)
    parser.add_argument('--budget', type=int, default=300, help='30-day USD alert threshold')
    args = parser.parse_args()
    if min(args.deadline, args.spill, args.batch_hours, args.budget, args.sets or 0) < 0:
        parser.error('Inputs must be nonnegative')
    print('Synthetic USD only; no live measurements. Rates per million fresh/cached/output:', RATES)
    print(DECISION, eligibility('structured-routing'))
    print('Hypothetical evidence complete:', eligibility('structured-routing', region=True, policy=True, evaluation=True))
    print('Transaction approval:', eligibility('approval'))
    for name in [args.scenario] if args.scenario else VARIANTS:
        rows = tuple(fixture(name))
        result = replay(rows, args.deadline)
        if args.scenario or name == 'baseline':
            print('case status incremental_ms model inputs cached outputs model_USD amount follow-up')
            for row in rows:
                print(row.case, row.status, row.ms, row.model, row.inputs, row.cached, row.outputs,
                      money(row.charge()), row.amount, row.follow_up)
            print('Case outcomes (ms):', result['ledger'])
        print(f"{name}: attempts={result['attempts']} 429={result['throttles']} p95={result['p95']}ms "
              f"good={result['good']}/{len(CASES)} model={money(result['tokens_cost'])} "
              f"total={money(result['total'])} unit={money(result['unit'])} {result['gate']}")
    print('Independent baseline capacity worksheet; PTU spend excludes queued work; Batch for async only')
    for volume in [args.sets] if args.sets is not None else (0, 100, 750, 1000, 1400, 1600):
        c = capacity(volume, spill_limit=args.spill, batch_hours=args.batch_hours)
        print(f"sets={volume} PAYG={money(c['payg'])} PTU={money(c['ptu'])} spill={c['spill']} "
              f"queued={c['queued']} {c['ptu_gate']} Batch={money(c['batch'])} {c['batch_gate']}")
    forecast = c['payg'] * 30
    alert = forecast >= args.budget * 1_000_000
    print(f"PAYG forecast (last volume, one window/day): {money(forecast)} vs ${args.budget}",
          'ALERT' if alert else 'below threshold', '- not a block; owner: Disputes FinOps')


if __name__ == '__main__':
    main()
