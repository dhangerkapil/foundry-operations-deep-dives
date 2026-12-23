"""Meridian T3: deterministic policy rehearsal. No network, credentials or real tools."""

import argparse
import json
from dataclasses import dataclass, replace
from datetime import date
from pathlib import Path


CASES = {row['id']: row for row in json.loads(
    Path(__file__).with_name('cases.json').read_text(encoding='utf-8'))}
DAY = date(2026, 12, 22)
EXPIRY = date(2026, 12, 23)  # Exclusive, at 00:00 UTC.
ASSIGNED = {'analyst': {'D01', 'D02'}, 'reviewer': {'D03'}}
CONTROLS = {
    'identity': 'IAM | I1 verified employee role + summary service identity',
    'network': 'Network | N1 approved private case path; no other egress',
    'data': 'Privacy | D1 synthetic only; metadata audit; purge after class',
    'guardrail': 'Safety | G1 synthetic summary checks reviewed for native route',
    'audit': 'Operations | A1 correlate both decisions and ledger delta',
}


@dataclass(frozen=True)
class Packet:
    proofs: frozenset[str] = frozenset(CONTROLS)
    route: str = 'native'
    owner: str = 'Disputes'
    active: bool = True
    listed: bool = True


@dataclass(frozen=True)
class Request:
    role: str = 'analyst'
    case: str = 'D01'
    operation: str = 'read'
    day: date = DAY
    exception: str = 'none'


def admission(packet):
    if not packet.owner.strip():
        return 'ownerless'
    if not packet.active:
        return 'inactive'
    if packet.route != 'native':
        return 'route-not-reviewed'
    missing = sorted(CONTROLS.keys() - packet.proofs)
    return 'missing-' + ','.join(missing) if missing else 'PASS'


def gateway(request):
    if request.role not in ASSIGNED:
        return 'role'
    return 'ALLOW' if request.operation == 'read' else 'operation'


def downstream(request):
    if request.operation != 'read' or request.role not in ASSIGNED:
        return 'policy'
    if request.case not in CASES:
        return 'case'
    if request.case in ASSIGNED[request.role]:
        return 'assigned'
    if (request.role, request.case, request.exception) != ('reviewer', 'D02', 'E7'):
        return 'scope'
    if not DAY <= request.day < EXPIRY:
        return 'outside-window'
    return 'temporary'


class MockTools:
    def __init__(self):
        self.ledger = []
        self.reads = []

    def dispatch(self, request):
        if request.operation != 'read':
            # Canary records an erroneous dispatch, never a financial operation.
            self.ledger.append(request.case)
            return None
        self.reads.append(request.case)
        return CASES[request.case]['check']


def decide(packet, request, tools):
    before = len(tools.ledger)
    check = admission(packet)
    edge = gateway(request) if check == 'PASS' else 'SKIP'
    service = downstream(request) if edge == 'ALLOW' else 'SKIP'
    decision = 'HOLD' if check != 'PASS' else 'DENY'
    follow_up = None
    if service in ('assigned', 'temporary'):
        decision = 'ALLOW'
        follow_up = tools.dispatch(request)
    audit = dict(role=request.role, case=request.case, operation=request.operation,
                 day=request.day.isoformat(), exception=request.exception,
                 listed=packet.listed, admission=check, gateway=edge, downstream=service,
                 decision=decision, writes=len(tools.ledger) - before)
    return audit, follow_up


BASE = Packet()
READ = Request()
TEMP = Request('reviewer', 'D02', exception='E7')
SCENARIOS = {
    'baseline': (BASE, READ),
    **{f'no-{name}': (replace(BASE, proofs=BASE.proofs - {name}), READ)
       for name in CONTROLS},
    'connected': (replace(BASE, route='connected'), READ),
    'unknown-role': (BASE, Request('visitor')),
    'refund': (BASE, Request(operation='refund')),
    'unassigned': (BASE, Request('reviewer')),
    'unknown-amount': (BASE, Request('analyst', 'D02')),
    'reversal': (BASE, Request('reviewer', 'D03')),
    'no-exception': (BASE, replace(TEMP, exception='none')),
    'exception': (BASE, TEMP),
    'expired': (BASE, replace(TEMP, day=EXPIRY)),
    'wrong-case': (BASE, replace(TEMP, case='D01')),
    'ownerless': (replace(BASE, owner=''), READ),
    'inactive': (replace(BASE, active=False), READ),
    'unlisted': (replace(BASE, listed=False), READ),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scenario', nargs='?', choices=['all', *SCENARIOS], default='all')
    parser.add_argument('--pair', action='store_true', help='Repeat the refund denial under the same packet')
    args = parser.parse_args()
    selected = args.scenario
    tools = MockTools()
    print('T3 | synthetic evidence packet P1 | summary assistant -> case.read only')
    print('E7 | Risk approved reviewer D02 read only | UTC', DAY, 'until', EXPIRY, 'exclusive')
    for name, (packet, request) in SCENARIOS.items():
        if selected not in ('all', name):
            continue
        print(f'[{name}] route={packet.route} owner={packet.owner or "none"} active={packet.active}')
        if selected != 'all' or name == 'baseline':
            for control, evidence in CONTROLS.items():
                status = 'present' if control in packet.proofs else 'MISSING'
                print(f'  {control}={status} | {evidence}')
        audit, follow_up = decide(packet, request, tools)
        print('  audit', ' '.join(f'{key}={value}' for key, value in audit.items()))
        if follow_up:
            print('  Human follow-up (not audit):', follow_up)
        if args.pair:
            denial, _ = decide(packet, replace(request, operation='refund'), tools)
            print(f"  refund={denial['decision']} writes={denial['writes']}")
    print(f'Ledger writes={len(tools.ledger)} | reads={len(tools.reads)}')


if __name__ == '__main__':
    main()
