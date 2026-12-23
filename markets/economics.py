"""Capital markets economics replay: integer cents, invented rates, no live prices.

A verdict is PASS only when every stated condition holds. Unit cost is the full
ledger (model, retries, review, reserved hours) divided by items that are correct,
on time and policy-compliant. With zero qualifying items the unit cost is
undefined (None), never 0.
"""

from dataclasses import dataclass, field, replace
from fractions import Fraction
from math import ceil

from . import HOLD, PASS


def minutes(clock):
    """'HH:MM' -> minutes after midnight."""
    hours, mins = clock.split(':')
    value = int(hours) * 60 + int(mins)
    if not (0 <= int(hours) < 24 and 0 <= int(mins) < 60):
        raise ValueError(f'invalid clock {clock!r}')
    return value


def reserved_cost(rate_cents, hours):
    """Reserved capacity bills every hour of the window, used or idle; part hours round up."""
    if rate_cents < 0 or hours < 0:
        raise ValueError('rate and hours must be non-negative')
    return rate_cents * ceil(hours)


def unit_cost(total_cents, qualified):
    """Cost per qualifying item as an exact Fraction of cents, or None when nothing qualified."""
    if qualified is None or qualified <= 0:
        return None
    return Fraction(total_cents, qualified)


def retry_headroom(budget_cents, spent_cents, retry_cents):
    """Whole retries that still fit the budget. Says nothing about time."""
    if retry_cents <= 0:
        raise ValueError('retry cost must be positive')
    return max(0, (budget_cents - spent_cents) // retry_cents)


@dataclass(frozen=True)
class Policy:
    case: str
    cutoff: str
    max_unit_cents: int | None = None
    max_total_cents: int | None = None
    required: int | None = None  # items that must qualify by the cutoff
    priority_required: int | None = None  # labeled priority items that must all be on time


@dataclass(frozen=True)
class Option:
    case: str
    name: str
    charges: tuple  # ((label, cents), ...) every line item incl. retries and review
    qualified: int | None  # correct, on time, compliant; None = not evidenced
    finished: str | None = None  # clock time the last required item finished
    priority_on_time: int | None = None
    automated_actions: int = 0  # closures, trades or other changes made by the model
    reported_total: int | None = None  # what the submitter claims the ledger totals

    @property
    def total(self):
        return sum(cents for _, cents in self.charges)


@dataclass(frozen=True)
class Result:
    verdict: str
    total_cents: int
    unit_cents: Fraction | None
    reasons: tuple = field(default_factory=tuple)

    def unit_dollars(self, places=4):
        return None if self.unit_cents is None else round(float(self.unit_cents) / 100, places)


def evaluate(option, policy):
    """Apply every condition; collect all hold reasons rather than stopping at the first."""
    if option.case != policy.case:
        raise ValueError('option and policy describe different cases')
    total = option.total
    unit = unit_cost(total, option.qualified)
    reasons = []
    if option.reported_total is not None and option.reported_total != total:
        reasons.append(f'ledger does not reconcile: reported {option.reported_total} vs line items {total} cents')
    if option.qualified is None:
        reasons.append('completion evidence missing; unknown is not success')
    elif unit is None:
        reasons.append('no qualifying items; unit cost undefined')
    if policy.required is not None and (option.qualified or 0) < policy.required:
        reasons.append(f'{option.qualified or 0}/{policy.required} qualified by cutoff')
    if option.finished is None or minutes(option.finished) > minutes(policy.cutoff):
        reasons.append(f'finished {option.finished or "unknown"} after cutoff {policy.cutoff}')
    if policy.priority_required is not None and (option.priority_on_time or 0) < policy.priority_required:
        reasons.append(f'priority recall {option.priority_on_time or 0}/{policy.priority_required}')
    if policy.max_unit_cents is not None and unit is not None and unit > policy.max_unit_cents:
        reasons.append(f'unit cost {float(unit):.3f} cents exceeds {policy.max_unit_cents}')
    if policy.max_total_cents is not None and total > policy.max_total_cents:
        reasons.append(f'total {total} cents exceeds {policy.max_total_cents}')
    if option.automated_actions:
        reasons.append(f'{option.automated_actions} automated action(s); model may not act')
    return Result(HOLD if reasons else PASS, total, unit, tuple(reasons))


# Fixtures: invented numbers that match the browser clinics in scenarios.js.
POLICIES = {
    'surveillance': Policy('surveillance', cutoff='23:59', max_unit_cents=10, priority_required=20),
    'breaks': Policy('breaks', cutoff='16:00', max_total_cents=16000, required=800),
    'research': Policy('research', cutoff='06:00', max_total_cents=15000, required=600),
}

OPTIONS = {
    'surveillance': (
        Option('surveillance', 'small model', (('model', 6000),), 940, '17:00', priority_on_time=19),
        Option('surveillance', 'two-stage', (('routing', 7000), ('review', 2200)), 950, '17:00', priority_on_time=20),
        Option('surveillance', 'large model', (('model', 9800), ('retries', 400)), 980, '17:00', priority_on_time=20),
    ),
    'breaks': (
        Option('breaks', 'pay as you go', (('model', 800 * 17), ('review', 2000)), 800, '15:55'),
        Option('breaks', 'reserved', (('reserved', reserved_cost(1800, 8)), ('review', 2000)), 800, '15:30'),
        Option('breaks', 'batch', (('batch incl. review', 8000),), 760, '16:05'),
    ),
    'research': (
        Option('research', 'deferred queue', (('deferred', 8500),), 590, '06:00'),
        Option('research', 'blended', (('deferred', 7000), ('reserved fallback', 6500), ('checks', 1500)), 600, '05:58'),
        Option('research', 'reserved only', (('reserved', reserved_cost(1800, 8)), ('checks', 1200)), 600, '05:10'),
    ),
}

EXPECTED = {  # option name that passes in each case
    'surveillance': 'two-stage',
    'breaks': 'pay as you go',
    'research': 'blended',
}


def replay(case):
    policy = POLICIES[case]
    return [(option.name, evaluate(option, policy)) for option in OPTIONS[case]]


def negative_controls():
    """Planted defects that a correct replay must hold. Returns {name: Result}."""
    large = OPTIONS['surveillance'][2]
    claimed = replace(large, name='large model, total misreported', reported_total=9800)
    zero = Option('breaks', 'outage: none reconciled', (('model', 0), ('review', 2000)), 0, '16:00')
    acting = replace(OPTIONS['breaks'][0], name='pay as you go, auto-amends trades', automated_actions=3)
    unproven = Option('research', 'seven reserved hours, untested',
                      (('reserved', reserved_cost(1800, 7)), ('checks', 1200)), None, None)
    return {
        'misreported_total': evaluate(claimed, POLICIES['surveillance']),
        'zero_successes': evaluate(zero, POLICIES['breaks']),
        'automated_action': evaluate(acting, POLICIES['breaks']),
        'unproven_window': evaluate(unproven, POLICIES['research']),
    }


def hidden_retry_trap():
    """Teaching trap: drop the retry line and the large model lands exactly on the
    inclusive ceiling and PASSES. Line items alone cannot reveal an omission; the
    ledger must be reconciled with the attempt log (see misreported_total)."""
    large = OPTIONS['surveillance'][2]
    return evaluate(replace(large, charges=(('model', 9800),)), POLICIES['surveillance'])


def main():
    for case in POLICIES:
        print(f'== {case}')
        for name, result in replay(case):
            unit = 'undefined' if result.unit_cents is None else f'${result.unit_dollars():.4f}'
            print(f'  {result.verdict:4} {name:16} total ${result.total_cents / 100:.2f} unit {unit}',
                  '; '.join(result.reasons))
    print('== negative controls (all must HOLD)')
    for name, result in negative_controls().items():
        print(f'  {result.verdict:4} {name}:', '; '.join(result.reasons) or 'no reason recorded')


if __name__ == '__main__':
    main()
