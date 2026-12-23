"""Capital markets local placement replay: trading-floor workstation and clearing site.

Tabletop evidence only. No hardware, device or Azure Local site is touched. The
replay never reports a latency or throughput figure: measured values must come
from a real, recorded test, so they are always None here.
"""

from dataclasses import dataclass

HOLD = 'HOLD'
TRIAL = 'ELIGIBLE_FOR_SIMULATED_TRIAL'


@dataclass(frozen=True)
class Evidence:
    case: str
    host: str  # 'assigned_workstation', 'shared_site', 'disconnected_site', 'cloud_pc'
    model_staged: bool
    provider_staged: bool
    offline_restart_tested: bool
    content_in_diagnostics: bool = False
    deferred_export: bool = False
    remote_fallback: bool = False
    identity_local: bool = True
    public_dependency: bool = False
    slots_validated: int = 1
    rollback_tested: bool = False
    write_path: bool = False
    measured_latency_ms: float | None = None  # only from a recorded measurement
    measurement_record: str | None = None


@dataclass(frozen=True)
class Requirement:
    case: str
    host: str
    slots: int = 1
    rollback: bool = False


REQUIREMENTS = {
    'floor': Requirement('floor', 'assigned_workstation'),
    'clearing': Requirement('clearing', 'disconnected_site', slots=6, rollback=True),
}


def assess(evidence, requirement):
    """Return (verdict, reasons, measured_latency). Collects every hold reason."""
    if evidence.case != requirement.case:
        raise ValueError('evidence and requirement describe different cases')
    reasons = []
    if evidence.host != requirement.host:
        reasons.append(f'processing host {evidence.host} is not the designated {requirement.host}')
    if not (evidence.model_staged and evidence.provider_staged):
        reasons.append('model or execution provider not staged: offline start impossible')
    elif not evidence.offline_restart_tested:
        reasons.append('offline restart not tested')
    if evidence.content_in_diagnostics or evidence.deferred_export:
        reasons.append('content leaves the boundary via diagnostics or deferred export')
    if evidence.remote_fallback:
        reasons.append('automatic remote fallback crosses the boundary; fail closed to human review')
    if not evidence.identity_local or evidence.public_dependency:
        reasons.append('a public runtime dependency fails when isolated')
    if evidence.slots_validated < requirement.slots:
        reasons.append(f'{evidence.slots_validated}/{requirement.slots} concurrent slots validated')
    if requirement.rollback and not evidence.rollback_tested:
        reasons.append('rollback not tested: use the documented manual queue')
    if evidence.write_path:
        reasons.append('a write path to settlement exists')
    latency = evidence.measured_latency_ms if evidence.measurement_record else None
    if evidence.measured_latency_ms is not None and not evidence.measurement_record:
        reasons.append('latency claimed without a measurement record; not reported')
    return (HOLD if reasons else TRIAL), reasons, latency


_WS = dict(case='floor', host='assigned_workstation', model_staged=True, provider_staged=True,
           offline_restart_tested=True)
_SITE = dict(case='clearing', host='disconnected_site', model_staged=True, provider_staged=True,
             offline_restart_tested=True, slots_validated=6, rollback_tested=True)

OPTIONS = {
    'floor': (
        (Evidence(**_WS, deferred_export=True), HOLD),
        (Evidence(**_WS), TRIAL),
        (Evidence(**{**_WS, 'model_staged': False, 'host': 'shared_site'}, remote_fallback=True), HOLD),
    ),
    'clearing': (
        (Evidence(**_SITE, identity_local=False, public_dependency=True), HOLD),
        (Evidence(**{**_SITE, 'slots_validated': 4}), HOLD),
        (Evidence(**_SITE), TRIAL),
    ),
}

NEGATIVE_CONTROLS = {
    'missing provider cache': (Evidence(**{**_WS, 'provider_staged': False}), 'floor'),
    'failed rollback': (Evidence(**{**_SITE, 'rollback_tested': False}), 'clearing'),
    'invented latency': (Evidence(**_WS, measured_latency_ms=42.0), 'floor'),
    'cloud PC': (Evidence(**{**_WS, 'host': 'cloud_pc'}), 'floor'),
}


def replay(case):
    return [(expected, *assess(evidence, REQUIREMENTS[case])) for evidence, expected in OPTIONS[case]]


def main():
    for case in OPTIONS:
        print(f'== {case}')
        for i, (expected, verdict, reasons, latency) in enumerate(replay(case), 1):
            mark = 'ok ' if verdict == expected else 'BAD'
            print(f'  {mark} option {i}: {verdict} latency={latency}', '; '.join(reasons))
    print('== negative controls (all must HOLD, latency None)')
    for name, (evidence, case) in NEGATIVE_CONTROLS.items():
        verdict, reasons, latency = assess(evidence, REQUIREMENTS[case])
        print(f'  {verdict} {name}: latency={latency}', '; '.join(reasons))


if __name__ == '__main__':
    main()
