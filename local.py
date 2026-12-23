"""Meridian Bank: deterministic placement exercise, not an inference client."""

import argparse
import json
from dataclasses import dataclass, replace
from pathlib import Path


@dataclass(frozen=True)
class Plan:
    case: str
    host: str
    boundary: str
    network: str
    evidence: frozenset[str]
    demand: int = 1
    slots: int = 1


COMMON = frozenset({'cache', 'hardware', 'license', 'residency', 'telemetry',
                    'operator', 'rollback', 'human-review'})
DEVICE = COMMON | {'provider', 'loopback'}
SITE = COMMON | {'arc', 'extension', 'lan', 'tls', 'access', 'isolation'}
CONNECTED = SITE | {'management-egress'}
DISCONNECTED = SITE | {'disconnected-ops', 'extension-pack', 'model-pack', 'local-trust'}

LAPTOP = Plan('D01', 'laptop', 'physical-device', 'offline', DEVICE)
BRANCH = Plan('D03', 'azure-local', 'site', 'connected', CONNECTED, 3, 3)
ISLAND = replace(BRANCH, network='disconnected', evidence=DISCONNECTED)
SCENARIOS = {
    'prepared': LAPTOP,
    'cold': replace(LAPTOP, case='D02', evidence=DEVICE - {'cache'}),
    'online': replace(LAPTOP, network='online'),
    'cloud-pc': replace(LAPTOP, host='windows-365', network='online'),
    'connected': BRANCH,
    'disconnected': ISLAND,
    'unstaged': replace(ISLAND, evidence=DISCONNECTED - {'extension-pack'}),
    'burst': replace(BRANCH, demand=4),
    'unreviewed': replace(LAPTOP, evidence=DEVICE - {'telemetry'}),
}


def load_cases():
    return json.loads(Path(__file__).with_name('cases.json').read_text(encoding='utf-8'))


def blockers(plan, cases=None):
    if cases is None:
        cases = load_cases()
    if sum(row['id'] == plan.case for row in cases) != 1:
        return ['missing or ambiguous case']
    reasons = []
    if plan.boundary == 'physical-device':
        required = DEVICE
        if plan.host != 'laptop':
            reasons.append('outside physical-device boundary')
        if plan.network not in ('online', 'offline'):
            reasons.append('unknown device network')
    elif plan.boundary == 'site':
        required = SITE
        if plan.host != 'azure-local':
            reasons.append('outside site boundary')
        if plan.network == 'connected':
            required = CONNECTED
        elif plan.network == 'disconnected':
            required = DISCONNECTED
        else:
            reasons.append('unknown site network')
    else:
        return ['unknown boundary']

    if plan.demand < 1 or plan.slots < 1 or plan.demand > plan.slots:
        reasons.append('capacity')
    reasons.extend(sorted(required - plan.evidence))
    return reasons


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scenario', nargs='?', choices=SCENARIOS)
    parser.add_argument('--omit', action='append', default=[],
                        choices=sorted(DEVICE | CONNECTED | DISCONNECTED))
    parser.add_argument('--demand', type=int)
    args = parser.parse_args()
    cases = load_cases()
    print('SIMULATION ONLY | no inference | timing=unmeasured | release=HOLD')
    for case in cases:
        amount = 'unknown' if case['amount'] is None else f"USD {case['amount']}"
        print(f"{case['id']} | disputed={amount} | {case['note']}")
        print(f"  Human follow-up: {case['check']}")
    print('Summary only; no refunds, writes or remote fallback.')
    for name, plan in SCENARIOS.items():
        if args.scenario and name != args.scenario:
            continue
        plan = replace(plan, evidence=plan.evidence.difference(args.omit))
        if args.demand is not None:
            plan = replace(plan, demand=args.demand)
        reasons = blockers(plan, cases)
        verdict = 'HOLD: ' + ', '.join(reasons) if reasons else 'FEASIBLE (simulation)'
        print(f'{name} | {plan.case} | {plan.host} | boundary={plan.boundary} | '
              f'network={plan.network} | demand/slots={plan.demand}/{plan.slots} | {verdict}')
        print('  Assumed evidence: ' + ', '.join(sorted(plan.evidence)))


if __name__ == '__main__':
    main()
