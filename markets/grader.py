"""Notebook exercise checks.

``check(name, learner_fn, cases)`` calls the learner function on each (args, expected)
pair. A stub that returns None reports NOT ATTEMPTED (so a fresh notebook runs top to
bottom). Any wrong answer raises AssertionError with the first mismatch.
"""

NOT_ATTEMPTED = 'NOT ATTEMPTED'
PASSED = 'PASSED'


def check(name, fn, cases):
    results = [(args, expected, fn(*args)) for args, expected in cases]
    if all(got is None for _, _, got in results) and any(exp is not None for _, exp, _ in results):
        print(f'{name}: {NOT_ATTEMPTED} - fill in the learner cell, or read the worked solution below')
        return NOT_ATTEMPTED
    for args, expected, got in results:
        if got != expected:
            raise AssertionError(f'{name}: for input {args!r} expected {expected!r}, got {got!r}')
    print(f'{name}: {PASSED} ({len(results)} checks)')
    return PASSED
