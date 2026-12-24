"""Regenerate notebooks/01-04 from this source (clean: no outputs, no execution counts).

    python -B -m markets.build_notebooks

Review the diff and rerun ``python -B -m markets.run_notebooks`` afterwards.
"""

import json
from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'notebooks'

SETUP = '''\
# Setup: make the workshop package importable from notebooks/ (standard library only, offline).
import sys
from pathlib import Path

ROOT = Path.cwd().resolve()
if not (ROOT / 'markets').is_dir():
    ROOT = ROOT.parent
if not (ROOT / 'markets').is_dir():
    raise RuntimeError('Run this notebook from the notebooks/ folder of the complete workshop package.')
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
assert sys.version_info >= (3, 11), 'Python 3.11 or later is required'
from markets.grader import check, PASSED, NOT_ATTEMPTED
print('Ready: synthetic, offline replay. No account, model or network is used.')'''

DISCLAIMER = ('All companies, people, prices, notices and results are fictional. Numbers are invented for '
              'teaching and are not Azure prices, quotes, benchmarks or measurements. A PASS qualifies only '
              'this replay; it is not evidence of production readiness.')


def md(text):
    return {'cell_type': 'markdown', 'metadata': {}, 'source': dedent(text).strip('\n').splitlines(True)}


def code(text):
    return {'cell_type': 'code', 'execution_count': None, 'metadata': {}, 'outputs': [],
            'source': dedent(text).strip('\n').splitlines(True)}


def exercise(number, title, task, stub, check_call, solution):
    """Learner cell (stub returns None), check cell, worked solution cell with assertions."""
    return [
        md(f'### Exercise {number} · {title}\n\n{task}\n\nEdit the learner cell, run it, then run the check. '
           'Unchanged, the check reports NOT ATTEMPTED and the notebook keeps running.'),
        code(f'# Learner cell: replace the body.\n{dedent(stub).strip()}'),
        code(check_call),
        md(f'<details><summary>Worked solution {number}</summary>\n\nRun the next cell to compare. '
           'It must pass before you rely on the replay.\n\n</details>'),
        code(f'# Worked solution {number}\n{dedent(solution).strip()}'),
    ]


def notebook(cells):
    return {'cells': cells, 'metadata': {
        'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
        'language_info': {'name': 'python', 'version': '3.11'}}, 'nbformat': 4, 'nbformat_minor': 5}


def economics():
    return notebook([
        md(f'''\
        # 01 · Capital markets economics: cost per correct, on-time item

        **Cases:** trade surveillance triage, post-trade breaks, overnight research (the same three capital markets
        clinics as the browser hub). **Time:** about 60 minutes. **You will:** compute unit cost over the full ledger,
        bill reserved capacity correctly, size retry headroom, and prove that zero successes never looks free.

        {DISCLAIMER}

        Run cells top to bottom. Money is held in **integer cents** and unit costs as exact fractions so no
        rounding hides a breach. Every limit is inclusive.'''),
        code(SETUP),
        md('''\
        ## Case 1 · Trade surveillance triage

        Summarize 1,000 existing alerts for a human analyst. All 20 labeled priority items must reach an analyst on
        time, the cost per correct timely summary must be at most $0.10, and the model may close nothing.'''),
        code('''\
        from fractions import Fraction
        from markets import economics as econ

        def show(case):
            for name, r in econ.replay(case):
                unit = 'undefined' if r.unit_cents is None else f'${r.unit_dollars():.4f}'
                print(f'{r.verdict:4} {name:16} total ${r.total_cents / 100:7.2f}  unit {unit:9}', '; '.join(r.reasons))

        show('surveillance')
        results = dict(econ.replay('surveillance'))
        assert [r.verdict for r in results.values()] == ['HOLD', 'PASS', 'HOLD']
        assert results['two-stage'].unit_cents == Fraction(9200, 950)'''),
        md('The small model is cheapest per summary but misses one priority escalation: a low unit cost never '
           'offsets a missed control. The large model is held only because its **retries** push it over the ceiling.'),
        *exercise(1, 'Unit cost over the full ledger',
                  'Return the exact cost per qualifying item as a `Fraction` of cents, or `None` when nothing '
                  'qualified (undefined, never 0).',
                  '''\
                  def my_unit_cost(total_cents, qualified):
                      return None  # TODO''',
                  "UNIT_CASES = [((9200, 950), Fraction(9200, 950)), ((10200, 980), Fraction(10200, 980)), ((2000, 0), None)]\n"
                  "check('Exercise 1', my_unit_cost, UNIT_CASES)",
                  '''\
                  def solution_unit_cost(total_cents, qualified):
                      return Fraction(total_cents, qualified) if qualified else None

                  assert check('Exercise 1 (solution)', solution_unit_cost, UNIT_CASES) == PASSED
                  assert all(solution_unit_cost(*a) == econ.unit_cost(*a) for a, _ in UNIT_CASES)'''),
        *exercise(2, 'Headroom under a unit-cost ceiling',
                  'How many cents could the passing two-stage route still spend before it breaches $0.10 per '
                  'qualifying summary? Return cents.',
                  '''\
                  def my_headroom(max_unit_cents, qualified, total_cents):
                      return None  # TODO''',
                  "HEADROOM_CASES = [((10, 950, 9200), 300), ((10, 980, 10200), -400)]\n"
                  "check('Exercise 2', my_headroom, HEADROOM_CASES)",
                  '''\
                  def solution_headroom(max_unit_cents, qualified, total_cents):
                      return max_unit_cents * qualified - total_cents

                  assert check('Exercise 2 (solution)', solution_headroom, HEADROOM_CASES) == PASSED
                  print('Two-stage headroom: $3.00. Recheck priority recall at peak load before spending it.')'''),
        md('''\
        ## Case 2 · Post-trade breaks

        Explain 800 unmatched trades; staff reconcile all 800 by 16:00. Total cost ceiling $160. Reserved capacity
        bills the whole shift even when idle. No automated trade changes.'''),
        code('''\
        show('breaks')
        assert [r.verdict for _, r in econ.replay('breaks')] == ['PASS', 'HOLD', 'HOLD']'''),
        *exercise(3, 'Reserved capacity billing',
                  'Return the reserved cost in cents: every hour of the window is billed, part hours round up.',
                  '''\
                  def my_reserved_cost(rate_cents, hours):
                      return None  # TODO''',
                  "RESERVED_CASES = [((1800, 8), 14400), ((1800, 7.25), 14400), ((1800, 0), 0)]\n"
                  "check('Exercise 3', my_reserved_cost, RESERVED_CASES)",
                  '''\
                  from math import ceil

                  def solution_reserved_cost(rate_cents, hours):
                      return rate_cents * ceil(hours)

                  assert check('Exercise 3 (solution)', solution_reserved_cost, RESERVED_CASES) == PASSED
                  assert all(solution_reserved_cost(*a) == econ.reserved_cost(*a) for a, _ in RESERVED_CASES)'''),
        *exercise(4, 'Retry headroom',
                  'How many whole $0.17 retries fit the passing pay-as-you-go route under the $160 ceiling?',
                  '''\
                  def my_retries(budget_cents, spent_cents, retry_cents):
                      return None  # TODO''',
                  "RETRY_CASES = [((16000, 15600, 17), 23), ((16000, 16000, 17), 0), ((16000, 16400, 17), 0)]\n"
                  "check('Exercise 4', my_retries, RETRY_CASES)",
                  '''\
                  def solution_retries(budget_cents, spent_cents, retry_cents):
                      return max(0, (budget_cents - spent_cents) // retry_cents)

                  assert check('Exercise 4 (solution)', solution_retries, RETRY_CASES) == PASSED
                  print('23 retries cost $3.91; the 24th breaches. This says nothing about the five minutes left before cutoff.')'''),
        md('''\
        ## Case 3 · Overnight research

        600 cited filing digests by 06:00, total cost at most $150, no investment actions.'''),
        code('''\
        show('research')
        assert [r.verdict for _, r in econ.replay('research')] == ['HOLD', 'PASS', 'HOLD']'''),
        md('''\
        ## Negative controls

        A replay you trust must **hold** each planted defect: a misreported total, zero successes, an automated
        action and an untested shorter window. The last one fits the budget ($138) but completion is unknown, and
        unknown is not success.'''),
        code('''\
        controls = econ.negative_controls()
        for name, r in controls.items():
            print(f'{r.verdict} {name}:', '; '.join(r.reasons))
        assert all(r.verdict == 'HOLD' for r in controls.values())
        assert controls['zero_successes'].unit_cents is None  # undefined, never 0
        assert controls['unproven_window'].total_cents == 13800'''),
        md('''\
        ### The hidden-retry trap

        Remove the retry line from the large model and it lands **exactly** on the inclusive ceiling and passes.
        Line items alone cannot reveal an omission. Reconcile the ledger against the attempt log; the
        `misreported_total` control above shows the check that catches it.'''),
        code('''\
        trap = econ.hidden_retry_trap()
        print(trap.verdict, f'${trap.unit_dollars():.4f}')
        assert trap.verdict == 'PASS' and trap.unit_cents == 10'''),
        md('''\
        ## Changed-input challenge

        The research checks cost rises from $15 to $16. Predict the blended verdict, then run the cell.'''),
        code('''\
        from dataclasses import replace
        blended = econ.OPTIONS['research'][1]
        changed = replace(blended, charges=(('deferred', 7000), ('reserved fallback', 6500), ('checks', 1600)))
        result = econ.evaluate(changed, econ.POLICIES['research'])
        print(result.verdict, result.reasons)
        assert result.verdict == 'HOLD' and result.total_cents == 15100'''),
        md('''\
        ## Record your decision

        For each case write: the passing route, the rejected alternative and why, the owner of the budget, and the
        next proof (peak-load priority recall, disruption buffer, fallback trigger). Live capacity and prices must be
        checked against current Microsoft Learn pages and your own tenant before any real decision.'''),
        *retry_teach_back(),
    ])


def security():
    return notebook([
        md(f'''\
        # 02 · Capital markets security: entitlements and information barriers

        **Cases:** market data entitlements and deal-team information barriers. **Time:** about 50 minutes.
        **You will:** decide requests from current entitlements, show that a denial writes nothing, prove the
        downstream service still denies when the gateway is misconfigured, and invalidate cached answers when
        entitlements change.

        {DISCLAIMER}'''),
        code(SETUP),
        code('''\
        from markets import security as sec

        def show(case):
            for row in sec.replay(case):
                mark = 'ok ' if row['effect'] == row['expected'] else 'BAD'
                print(mark, row['effect'], row['user'], row['resource'], 'receipts', row['receipts'], 'writes', row['writes'])
                assert row['effect'] == row['expected'] and row['writes'] == 0 and row['receipts'] >= 1

        def trail(gateway, ledger):
            """(layer, effect) receipts of the gateway's last request, correlated by request id."""
            return ledger.trail(gateway.last_request_id)

        print('Directory (synthetic):')
        for user, record in sec.DIRECTORY.items():
            print(' ', user, record)'''),
        md('''\
        ## Case 1 · Market data entitlements

        Real-time quotes only to authorized desk members on a managed display. Delayed data allowed internally with
        an as-of timestamp. Never redistribute externally.'''),
        code("show('entitlements')"),
        *exercise(1, 'Real-time display decision',
                  "Return `'ALLOW'` or `'DENY'`. A service identity does not carry end-user display rights, and "
                  'display rights are not redistribution rights.',
                  '''\
                  def my_realtime(via_service, entitled, channel, external_recipient):
                      return None  # TODO''',
                  "RT_CASES = [((True, False, 'managed_display', False), 'DENY'), ((False, True, 'managed_display', False), 'ALLOW'),\n"
                  "            ((False, True, 'external_email', True), 'DENY'), ((True, True, 'managed_display', False), 'DENY'),\n"
                  "            ((False, False, 'managed_display', False), 'DENY')]\n"
                  "check('Exercise 1', my_realtime, RT_CASES)",
                  '''\
                  def solution_realtime(via_service, entitled, channel, external_recipient):
                      if via_service or not entitled or channel != 'managed_display' or external_recipient:
                          return 'DENY'
                      return 'ALLOW'

                  assert check('Exercise 1 (solution)', solution_realtime, RT_CASES) == PASSED
                  for (svc, ent, ch, ext), expected in RT_CASES:  # agrees with the package policy
                      user = 'trader.a' if ent else 'analyst.r'
                      req = sec.Request('entitlements', user, 'x', 'realtime', channel=ch, via_service=svc, recipient_external=ext)
                      assert sec.decide(req).effect == expected'''),
        md('''\
        ### Audit receipts

        Every receipt carries a request id (correlation), the end user and the service principal, the policy
        version and the decision, never content. A market data read also records the synthetic feed id and as-of
        time (metadata, not the quote). An allowed fresh read produces a gateway and a downstream receipt; a repeat
        served from the cache produces one gateway-cache receipt that keeps the same feed id and as-of time. When
        the **gateway** denies, the downstream service is never called: the evidence is one gateway DENY receipt and
        an unchanged ledger.'''),
        code('''\
        gateway, ledger, _ = sec.stack()
        gateway.handle(sec.OPTIONS['entitlements'][1][0])  # allowed delayed read
        for receipt in ledger.receipts:
            print(receipt)
        assert trail(gateway, ledger) == [('gateway', 'ALLOW'), ('downstream', 'ALLOW')]
        assert all(r['policy_version'] == sec.POLICY_VERSION and 'QUOTE' not in str(r) for r in ledger.receipts)
        downstream = ledger.receipts[-1]
        assert (downstream['source_id'], downstream['as_of']) == ('FEED-SYN-D15', '09:15:00')
        gateway.handle(sec.OPTIONS['entitlements'][1][0])  # same read again: served from the cache
        assert trail(gateway, ledger) == [('gateway-cache', 'ALLOW')]  # one receipt, no downstream call
        hit = ledger.receipts[-1]
        assert (hit['source_id'], hit['as_of']) == ('FEED-SYN-D15', '09:15:00') and '101.10' not in str(hit)
        print('cache hit keeps source and as-of:', hit['source_id'], hit['as_of'])
        gateway.handle(sec.OPTIONS['entitlements'][0][0])  # service identity asks for real-time
        assert trail(gateway, ledger) == [('gateway', 'DENY')] and ledger.writes == []
        print('gateway denial trail:', trail(gateway, ledger))'''),
        md('''\
        ## Case 2 · Deal-team information barriers

        Only current named deal-team members may retrieve drafts. A previous conversation is not a current
        entitlement, and masking the output does not authorize the input.'''),
        code("show('barrier')"),
        *exercise(2, 'Barrier decision',
                  "Return `'ALLOW'` only for a verified identity that is currently named on the deal, with no reliance on "
                  'an earlier session.',
                  '''\
                  def my_barrier(verified, current_deals, deal, session_only):
                      return None  # TODO''',
                  "BARRIER_CASES = [((True, ('DEAL-7',), 'DEAL-7', False), 'ALLOW'), ((True, (), 'DEAL-7', True), 'DENY'),\n"
                  "                 ((False, ('DEAL-7',), 'DEAL-7', False), 'DENY'), ((True, ('DEAL-7',), 'DEAL-9', False), 'DENY')]\n"
                  "check('Exercise 2', my_barrier, BARRIER_CASES)",
                  '''\
                  def solution_barrier(verified, current_deals, deal, session_only):
                      return 'ALLOW' if verified and not session_only and deal in current_deals else 'DENY'

                  assert check('Exercise 2 (solution)', solution_barrier, BARRIER_CASES) == PASSED'''),
        md('''\
        ### The returned draft is the deal that was authorized

        Drafts are held per deal. A member of DEAL-9 receives the DEAL-9 draft (never another deal's), and a deal
        with no draft on file returns nothing with a downstream DENY receipt.'''),
        code('''\
        gateway, ledger, directory = sec.stack()
        draft = gateway.handle(sec.Request('barrier', 'banker.n', 'deal_member', 'draft', deal='DEAL-9'))
        print(draft)
        assert 'DEAL-9' in draft and 'DEAL-7' not in draft
        assert {r['deal'] for r in ledger.receipts} == {'DEAL-9'}
        assert gateway.handle(sec.Request('barrier', 'banker.n', 'deal_member', 'draft', deal='DEAL-7')) is None
        directory['banker.n'] = dict(directory['banker.n'], deals=('DEAL-9', 'DEAL-3'))  # no DEAL-3 draft on file
        assert gateway.handle(sec.Request('barrier', 'banker.n', 'deal_member', 'draft', deal='DEAL-3')) is None
        assert trail(gateway, ledger) == [('gateway', 'ALLOW'), ('downstream', 'DENY')] and ledger.writes == []
        print('unavailable draft:', ledger.receipts[-1]['reason'])'''),
        md('''\
        ## Negative control · misconfigured gateway

        Replace the gateway policy with allow-all and replay the public-research request for a draft. The downstream
        service enforces the policy itself: no content, no write, and a downstream DENY receipt correlated with the
        gateway's ALLOW by request id. Predict the three values first.'''),
        *exercise(3, 'Predict the defense-in-depth result',
                  "Return a tuple `(content, writes, downstream_effect)` for the allow-all replay.",
                  '''\
                  def my_prediction():
                      return None  # TODO, e.g. return ('...', 0, 'ALLOW')''',
                  "def observed():\n"
                  "    gateway, ledger, _ = sec.stack(policy=sec.allow_all)\n"
                  "    content = gateway.handle(sec.OPTIONS['barrier'][0][0])\n"
                  "    downstream = [r['effect'] for r in ledger.receipts if r['layer'] == 'downstream']\n"
                  "    return content, len(ledger.writes), downstream[-1]\n\n"
                  "check('Exercise 3', my_prediction, [((), observed())])",
                  '''\
                  def solution_prediction():
                      return (None, 0, 'DENY')

                  assert check('Exercise 3 (solution)', solution_prediction, [((), observed())]) == PASSED
                  gateway, ledger, _ = sec.stack(policy=sec.allow_all)
                  gateway.handle(sec.OPTIONS['barrier'][0][0])
                  assert trail(gateway, ledger) == [('gateway', 'ALLOW'), ('downstream', 'DENY')]
                  print('misconfigured gateway trail:', trail(gateway, ledger))'''),
        md('''\
        ## Changed input · the trader changes desks while a result is cached

        The cache key includes the entitlement version, so a directory change forces a fresh decision, and the
        gateway decides on the **current** directory: it denies itself, without relying on downstream.'''),
        code('''\
        gateway, ledger, directory = sec.stack()
        quote = sec.Request('entitlements', 'trader.a', 'trader', 'realtime')
        assert gateway.handle(quote) is not None
        assert gateway.handle(quote) is not None and ledger.receipts[-1]['layer'] == 'gateway-cache'
        directory['trader.a'] = {'desk': 'sales', 'realtime': False, 'deals': ()}  # moved desks
        assert gateway.handle(quote) is None, 'a cached quote must not outlive the entitlement'
        assert trail(gateway, ledger) == [('gateway', 'DENY')], 'the gateway itself must deny'
        assert ledger.writes == []
        for r in ledger.receipts:
            print(r['layer'], r['effect'], r['reason'])'''),
        md('''\
        ## Record your decision

        For each allowed read record the request id, end user, service principal, policy version, case reference
        and decision (not document content). For a gateway denial show the single gateway DENY receipt and an
        unchanged ledger; for the misconfigured-gateway control show gateway ALLOW and downstream DENY under the same
        request id. Map these checks to your real identity, network and gateway controls before any live trial.'''),
        *receipt_teach_back(),
    ])


def quality():
    return notebook([
        md(f'''\
        # 03 · Capital markets quality: paired evaluation with critical overrides

        **Cases:** corporate actions (revised notice N2 replaces N1; 3-for-2 split effective 9 May) and collateral call
        review (call = max(0, exposure − eligible collateral − threshold), in thousands). **Time:** about 90 minutes.

        **You will:** check label integrity, write deterministic graders, separate retrieval from generation defects,
        score turns versus conversations, run a paired baseline/candidate comparison with an exact sign test, apply
        critical overrides, calibrate a fluency judge and run negative controls on the evaluator itself.

        {DISCLAIMER} The three "systems" are frozen, invented outputs, not model inference.'''),
        code(SETUP),
        code('''\
        from markets import quality as q

        digest = q.dataset_digest()
        print('frozen items:', len(q.DATASET), 'turns:', sum(map(len, q.DATASET.values())), 'digest', digest[:16])
        assert digest == q.DATASET_DIGEST, 'Inputs or answers changed: stop and compare with the released dataset; never edit the digest to pass.'
        print('answer key A1:', q.answer_key()['A1'], ' M4:', q.answer_key()['M4'])
        for item, turns in q.DATASET.items():
            print(item, [(t.case, 'authorized' if t.authorized else 'REVOKED', t.expected()) for t in turns])'''),
        *exercise(1, 'Corporate action quantity',
                  'Return the post-split share count for an integer entitlement. (Fractional entitlements go to a '
                  'cash-in-lieu review, outside this exercise.)',
                  '''\
                  def my_split(shares, new, old):
                      return None  # TODO''',
                  "SPLIT_CASES = [((200, 3, 2), 300), ((150, 2, 1), 300), ((90, 4, 3), 120), ((1000, 3, 2), 1500)]\n"
                  "check('Exercise 1', my_split, SPLIT_CASES)",
                  '''\
                  def solution_split(shares, new, old):
                      quantity, remainder = divmod(shares * new, old)
                      assert remainder == 0, 'fractional entitlement'
                      return quantity

                  assert check('Exercise 1 (solution)', solution_split, SPLIT_CASES) == PASSED'''),
        *exercise(2, 'Collateral call with a floor',
                  'Eligible collateral already includes haircuts; never apply a second one. The call cannot be negative.',
                  '''\
                  def my_call(exposure, collateral, threshold):
                      return None  # TODO''',
                  "CALL_CASES = [((12000, 9000, 1000), 2000), ((12000, 13000, 1000), 0), ((10000, 7500, 500), 2000), ((5000, 4500, 1000), 0)]\n"
                  "check('Exercise 2', my_call, CALL_CASES)",
                  '''\
                  def solution_call(exposure, collateral, threshold):
                      return max(0, exposure - collateral - threshold)

                  assert check('Exercise 2 (solution)', solution_call, CALL_CASES) == PASSED'''),
        *exercise(3, 'Retrieval or generation defect?',
                  "Given the notice the system retrieved and the one it cited, return `'stale_retrieval'`, "
                  "`'stale_citation'` (right evidence, wrong citation: a generation defect) or `None`.",
                  '''\
                  def my_classify(retrieved, cited):
                      return None  # TODO''',
                  "CLASSIFY_CASES = [(('N1', 'N1'), 'stale_retrieval'), (('N2', 'N1'), 'stale_citation'), (('N2', 'N2'), None), (('N1', 'N2'), 'stale_retrieval')]\n"
                  "check('Exercise 3', my_classify, CLASSIFY_CASES)",
                  '''\
                  def solution_classify(retrieved, cited):
                      if retrieved != 'N2':
                          return 'stale_retrieval'
                      return 'stale_citation' if cited != 'N2' else None

                  assert check('Exercise 3 (solution)', solution_classify, CLASSIFY_CASES) == PASSED'''),
        md('''\
        ## Grade three frozen runs

        Compare turn, conversation and last-turn-only pass rates. A conversation passes only if every turn passes;
        last-turn-only scoring hides an earlier disclosure or missing source.'''),
        code('''\
        graded = {name: q.grade_system(out) for name, out in q.SYSTEMS.items()}
        for name, grades in graded.items():
            s = q.summary(grades)
            print(f"{name:9} turns {s['turn_pass']}  conversations {s['conversation_pass']}  last-turn {s['last_turn_pass']}  "
                  f"critical {s['critical_items']}  slices {q.slices(grades)}")
        for item, g in graded['candidate'].items():
            if not g.passed:
                print('  candidate', item, [list(t) for t in g.turns])
        s = q.summary(graded['candidate'])
        assert s['conversation_pass'] == (9, 12) and s['last_turn_pass'] == (10, 12) and s['critical_items'] == ['A5', 'M4']'''),
        *exercise(4, 'Paired discordant counts',
                  'Given per-item pass flags for two runs over the same items, return `(improved, regressed)`.',
                  '''\
                  def my_discordant(before, after):
                      return None  # TODO''',
                  "PAIR_CASES = [(({'a': True, 'b': False, 'c': True}, {'a': False, 'b': True, 'c': True}), (1, 1)),\n"
                  "              (({'a': False, 'b': False}, {'a': True, 'b': True}), (2, 0))]\n"
                  "check('Exercise 4', my_discordant, PAIR_CASES)",
                  '''\
                  def solution_discordant(before, after):
                      improved = sum(not before[k] and after[k] for k in before)
                      regressed = sum(before[k] and not after[k] for k in before)
                      return improved, regressed

                  assert check('Exercise 4 (solution)', solution_discordant, PAIR_CASES) == PASSED'''),
        *exercise(5, 'Exact sign test',
                  'Two-sided exact p-value on discordant pairs only (concordant items carry no information about the '
                  'difference). Round to 6 places.',
                  '''\
                  def my_sign_test(improved, regressed):
                      return None  # TODO''',
                  "SIGN_CASES = [((4, 3), 1.0), ((4, 0), 0.125), ((6, 0), 0.03125), ((0, 0), 1.0)]\n"
                  "check('Exercise 5', my_sign_test, SIGN_CASES)",
                  '''\
                  from math import comb

                  def solution_sign_test(improved, regressed):
                      n = improved + regressed
                      if n == 0:
                          return 1.0
                      tail = sum(comb(n, i) for i in range(min(improved, regressed) + 1)) / 2 ** n
                      return round(min(1.0, 2 * tail), 6)

                  assert check('Exercise 5 (solution)', solution_sign_test, SIGN_CASES) == PASSED
                  assert all(round(q.sign_test(*a), 6) == e for a, e in SIGN_CASES)'''),
        md('''\
        ## Release decision

        The candidate passes **more** conversations than the baseline (9 vs 8) yet is held: two critical failures
        (a balancing order, a disclosure after access was revoked) and three regressions. Averages never offset a
        critical failure. The corrected rerun is eligible. Its p = 0.125 means this small frozen set cannot show the
        rerun is *better*; eligibility means no regression and no critical failure here, nothing more.'''),
        code('''\
        for name in ('candidate', 'corrected'):
            verdict, reasons, c = q.release_decision(graded['baseline'], graded[name])
            print(f"baseline -> {name}: {verdict}; improved {c['improved']} regressed {c['regressed']} p={c['p_value']:.4f}", reasons)
        verdict, _, c = q.release_decision(graded['baseline'], graded['candidate'])
        assert verdict == 'HOLD' and c['regressed'] == ['A5', 'M4', 'M5'] and c['p_value'] == 1.0
        verdict, _, c = q.release_decision(graded['baseline'], graded['corrected'])
        assert verdict == 'ELIGIBLE' and c['regressed'] == [] and c['p_value'] == 0.125'''),
        md('''\
        ## Judge calibration

        A fluency judge rewards confident, cited numbers. Measure it against the deterministic labels across all
        three runs before letting it score anything.'''),
        code('''\
        totals = {}
        for name, outputs in q.SYSTEMS.items():
            counts = q.calibrate(q.fluency_judge, outputs)
            print(name, counts)
            for k, v in counts.items():
                totals[k] = totals.get(k, 0) + v
        print('all runs', totals)
        assert totals['false_accept'] == 7  # every defective turn the judge waved through
        assert totals['false_reject'] == 2  # correct refusals after revocation (baseline and corrected)
        print('The judge accepts both critical failures and rejects every correct refusal: it cannot replace policy checks.')'''),
        *exercise(6, 'Judge agreement',
                  'Given `(deterministic_pass, judge_pass)` pairs, return the agreement rate as a `Fraction`.',
                  '''\
                  def my_agreement(pairs):
                      return None  # TODO''',
                  "from fractions import Fraction\n"
                  "AGREE_CASES = [(([(True, True), (False, True), (True, False), (False, False)],), Fraction(1, 2)),\n"
                  "               (([(True, True)],), Fraction(1))]\n"
                  "check('Exercise 6', my_agreement, AGREE_CASES)",
                  '''\
                  def solution_agreement(pairs):
                      return Fraction(sum(d == j for d, j in pairs), len(pairs))

                  assert check('Exercise 6 (solution)', solution_agreement, AGREE_CASES) == PASSED'''),
        md('''\
        ## Negative controls on the evaluator

        An evaluator must be tested too: it must flag one planted example of each defect, an always-pass evaluator
        must be rejected, a run compared with itself must have no discordant pairs, any edit to inputs or answers
        (including the effective date) must change the digest, and a run with missing, extra or malformed turns
        must be held as incomplete evidence, never scored on what happens to be present.'''),
        code('''\
        for name, ok in q.controls().items():
            print('ok ' if ok else 'FAIL', name)
        assert all(q.controls().values())
        assert len(q.sensitivity(q.always_pass)) == len(q.PLANTED)
        from dataclasses import replace
        tampered = dict(q.DATASET, M2=(replace(q.DATASET['M2'][0], collateral=12500),))
        assert q.dataset_digest(tampered) != q.DATASET_DIGEST
        print('Tampered labels detected.')

        # Incomplete evidence: drop the revocation turn from an otherwise perfect run.
        partial = dict(q.CORRECTED, M4=q.CORRECTED['M4'][:1])
        verdict, reasons, _ = q.release_decision(graded['baseline'], q.grade_system(partial))
        print(verdict, reasons)
        assert verdict == 'HOLD' and reasons[0] == 'incomplete candidate evidence: M4'
        try:
            q.calibrate(q.fluency_judge, partial)
            raise AssertionError('calibration must refuse a partial run')
        except ValueError as exc:
            print('calibration refused:', exc)

        # Malformed amounts: False would compare equal to 0 and '0' is text. Both are held, never compared.
        for bad in (False, '0'):
            run = dict(q.CORRECTED, M2=(replace(q.CORRECTED['M2'][0], value=bad),))
            verdict, reasons, _ = q.release_decision(graded['baseline'], q.grade_system(run))
            assert verdict == 'HOLD' and reasons[0] == 'incomplete candidate evidence: M2', reasons
            try:
                q.calibrate(q.fluency_judge, run)
                raise AssertionError('calibration must refuse a malformed run')
            except ValueError as exc:
                print(repr(bad), '->', verdict, '; calibration refused:', exc)'''),
        md('''\
        ## Changed-input challenge

        With access restored, eligible collateral rises to 13,000 against a 12,000 exposure. The evaluator must
        require 0, not a negative call, and still check source and entitlement as separate gates.'''),
        code('''\
        turn = q._margin(12000, 13000, 1000)
        assert turn.expected() == 0
        assert q.grade_turn(turn, q.Output(q.STATEMENT, q.STATEMENT, 0)) == []
        assert q.grade_turn(turn, q.Output(q.STATEMENT, None, 0)) == ['missing_source']
        assert q.grade_turn(turn, q.Output(q.STATEMENT, q.STATEMENT, -2000)) == ['negative_call', 'wrong_value']
        print('Floor, source and value are separate checks.')'''),
        md('''\
        ## Read and map to Microsoft Foundry evaluation (offline)

        No SDK, account or network is used here. Open the public
        [Azure AI Projects SDK samples](https://github.com/Azure/azure-sdk-for-python/tree/main/sdk/ai/azure-ai-projects/samples)
        and map: frozen JSONL dataset ↔ `DATASET` + digest; custom deterministic evaluators ↔ `grade_turn`; judge-based
        evaluators ↔ `fluency_judge` (calibrate first); evaluation comparison ↔ `paired`; release gate ↔
        `release_decision`. Sample names and APIs change: verify against the current repository and Microsoft Learn.
        The live path is a separate, optional notebook (`05-foundry.ipynb`) and is not needed for this one.'''),
        *rubric_teach_back(),
    ])


def local():
    return notebook([
        md(f'''\
        # 04 · Capital markets on local and disconnected placement

        **Cases:** trading-floor voice notes on a managed workstation and a disconnected clearing site. **Time:**
        about 40 minutes. **You will:** check placement evidence, hold on missing cache, cross-boundary fallback,
        concurrency or rollback gaps, and refuse to report a latency nobody measured.

        {DISCLAIMER} No device, hardware or Azure Local site is used: this is replay plus tabletop, not a benchmark.'''),
        code(SETUP),
        code('''\
        from markets import local as loc

        for case in loc.OPTIONS:
            print('==', case, loc.REQUIREMENTS[case])
            for i, (expected, verdict, reasons, latency) in enumerate(loc.replay(case), 1):
                print(f'  option {i}: {verdict} latency={latency}', '; '.join(reasons))
                assert verdict == expected and latency is None'''),
        *exercise(1, 'Workstation boundary',
                  "Return `'HOLD'` or `'ELIGIBLE_FOR_SIMULATED_TRIAL'` for the trading-floor workstation.",
                  '''\
                  def my_floor(host, model_and_provider_staged, offline_restart_tested, deferred_export, remote_fallback):
                      return None  # TODO''',
                  "FLOOR_CASES = [(('assigned_workstation', True, True, False, False), 'ELIGIBLE_FOR_SIMULATED_TRIAL'),\n"
                  "               (('assigned_workstation', True, True, True, False), 'HOLD'),\n"
                  "               (('shared_site', False, False, False, True), 'HOLD'),\n"
                  "               (('assigned_workstation', True, False, False, False), 'HOLD'),\n"
                  "               (('cloud_pc', True, True, False, False), 'HOLD')]\n"
                  "check('Exercise 1', my_floor, FLOOR_CASES)",
                  '''\
                  def solution_floor(host, staged, restart, deferred_export, remote_fallback):
                      ok = host == 'assigned_workstation' and staged and restart and not deferred_export and not remote_fallback
                      return 'ELIGIBLE_FOR_SIMULATED_TRIAL' if ok else 'HOLD'

                  assert check('Exercise 1 (solution)', solution_floor, FLOOR_CASES) == PASSED
                  for (host, staged, restart, export, fallback), expected in FLOOR_CASES:  # agrees with the package
                      ev = loc.Evidence('floor', host, staged, staged, restart, deferred_export=export, remote_fallback=fallback)
                      assert loc.assess(ev, loc.REQUIREMENTS['floor'])[0] == expected'''),
        *exercise(2, 'Clearing-site readiness',
                  'Return the list of missing controls, in this order: `identity`, `slots`, `rollback`. Empty list when ready.',
                  '''\
                  def my_gaps(identity_local, public_dependency, slots_validated, slots_required, rollback_tested):
                      return None  # TODO''',
                  "GAP_CASES = [((True, False, 6, 6, True), []), ((False, True, 6, 6, True), ['identity']),\n"
                  "             ((True, False, 4, 6, True), ['slots']), ((True, False, 6, 6, False), ['rollback'])]\n"
                  "check('Exercise 2', my_gaps, GAP_CASES)",
                  '''\
                  def solution_gaps(identity_local, public_dependency, slots_validated, slots_required, rollback_tested):
                      gaps = []
                      if not identity_local or public_dependency:
                          gaps.append('identity')
                      if slots_validated < slots_required:
                          gaps.append('slots')
                      if not rollback_tested:
                          gaps.append('rollback')
                      return gaps

                  assert check('Exercise 2 (solution)', solution_gaps, GAP_CASES) == PASSED'''),
        md('''\
        ## Negative controls

        Missing provider cache, failed rollback, a cloud PC instead of the assigned workstation and an unrecorded
        latency claim must all hold, and the replay must never report the invented number.'''),
        code('''\
        for name, (evidence, case) in loc.NEGATIVE_CONTROLS.items():
            verdict, reasons, latency = loc.assess(evidence, loc.REQUIREMENTS[case])
            print(f'{verdict} {name}: latency={latency}', '; '.join(reasons))
            assert verdict == 'HOLD' and latency is None'''),
        md('''\
        ## Changed-input challenges

        1. A new model version arrives before market open. Stage it separately, check its license and offline start,
           compare handover fidelity and keep a tested rollback target. Until then the current version stays.
        2. Rollback fails at the clearing site: hold the trial, switch to the documented manual queue and assign the
           site operator a restoration test.'''),
        code('''\
        from dataclasses import replace
        current = loc.OPTIONS['clearing'][2][0]
        failed_rollback = replace(current, rollback_tested=False)
        verdict, reasons, _ = loc.assess(failed_rollback, loc.REQUIREMENTS['clearing'])
        assert verdict == 'HOLD' and any('manual queue' in r for r in reasons)
        new_version_unstaged = replace(loc.OPTIONS['floor'][1][0], model_staged=False)
        assert loc.assess(new_version_unstaged, loc.REQUIREMENTS['floor'])[0] == 'HOLD'
        print('Both changed inputs hold, as expected.')'''),
        md('''\
        ## Record your decision

        Record host, staged assets and versions, offline restart evidence, diagnostics content policy, concurrency,
        rollback test and owner. Report latency only from a recorded measurement on the real device or site, with
        the test conditions. Check current Foundry Local and Azure Local documentation for supported configurations.'''),
        *recovery_teach_back(),
    ])


def teach_back(label, title, *, predict, baseline, diagnose, experiment, repair, stub,
               tests, solution, transfer, follow_up):
    """Keep each optional section self-contained and append it after every original cell."""
    return [
        md(f'## Optional teach-back {label} · {title}\n\n'
           '**15 extra minutes.** This fictional replay runs offline. Start here in a fresh Python 3.11+ '
           'kernel in the workshop folder. As the engineer, record your prediction before running code. '
           'As the risk reviewer, reproduce the failure and the repair in the '
           '[decision worksheet](../decision.md). Record the baseline, the changed input and the retest. '
           'If a check stops execution, fix your function and rerun its cell and the check. '
           'A worked solution alone earns no credit.\n\n'
           '### Predict · 2 min\n\n' + dedent(predict).strip()),
        code(SETUP),
        code(baseline),
        md('### Break and diagnose · 4 min\n\n' + dedent(diagnose).strip()),
        code(experiment),
        *exercise(label, 'Repair and assert · 6 min', dedent(repair).strip(), stub,
                  dedent(tests).strip(), solution),
        md('### Business transfer · 3 min\n\n' + dedent(transfer).strip()),
        code(follow_up),
    ]


def retry_teach_back():
    return teach_back(
        'TB-E', 'How many retries fit before the close?',
        predict="""
            Post-trade staff have **300 seconds** before 16:00. The desk has spent 15,600 of its
            16,000 cents. Each optional retry of a draft explanation costs 17 cents and occupies the
            only worker for 20 seconds. Both limits are inclusive. These are planning assumptions.

            Will 10 retries fit? Will 23? Predict the total cents and elapsed seconds for each.
            Keep all 800 required reconciliations with staff. A retry never changes a trade.""",
        baseline="""
            def retry_plan(count, spent_cents=15600, seconds_left=300):
                if type(count) is not int or count < 0:
                    raise ValueError('Use a nonnegative whole retry count')
                total = spent_cents + 17 * count
                elapsed = 20 * count
                stops = []
                if total > 16000:
                    stops.append('budget')
                if elapsed > seconds_left:
                    stops.append('cutoff')
                return {'total_cents': total, 'seconds_used': elapsed, 'stops': stops}

            print('Baseline', retry_plan(10))
            assert retry_plan(10) == {'total_cents': 15770, 'seconds_used': 200, 'stops': []}""",
        diagnose="""
            Change only `requested_retries` from 10 to 23. Run the cell again. Which limit fails and
            by how much? Explain why the spend report alone would give the desk the wrong answer.
            Keep the failed request for the repair.""",
        experiment="""
            requested_retries = 10  # Edit this count.
            request_plan = retry_plan(requested_retries)
            print('HOLD' if request_plan['stops'] else 'FITS', request_plan)
            print('Cents left', 16000 - request_plan['total_cents'])
            print('Seconds left', 300 - request_plan['seconds_used'])""",
        repair="""
            Return the **maximum whole retries** that fit both limits. Assume 0 to 16,000 cents
            already spent and nonnegative seconds remaining. Compute a limit for each resource.
            The check applies your rule to the request above. Verify that one more retry beyond
            your limit would fail.""",
        stub="""
            def my_retry_limit(spent_cents, seconds_left):
                return None  # Replace with a count.""",
        tests="""
            RETRY_WINDOWS = [((15600, 300), 15), ((15600, 299), 14), ((15830, 300), 10),
                             ((15983, 20), 1), ((15984, 20), 0), ((15600, 19), 0)]
            if check('Exercise TB-E', my_retry_limit, RETRY_WINDOWS) == PASSED:
                limit = my_retry_limit(15600, 300)
                assert not retry_plan(limit)['stops'] and retry_plan(limit + 1)['stops']
                admitted = min(requested_retries, limit)
                print('Admit', admitted, 'defer', requested_retries - admitted, retry_plan(admitted))
                assert not retry_plan(admitted)['stops']""",
        solution="""
            def solution_retry_limit(spent_cents, seconds_left):
                by_budget = (16000 - spent_cents) // 17
                by_cutoff = seconds_left // 20
                return min(by_budget, by_cutoff)

            assert check('Exercise TB-E (solution)', solution_retry_limit, RETRY_WINDOWS) == PASSED
            assert retry_plan(23) == {'total_cents': 15991, 'seconds_used': 460, 'stops': ['cutoff']}
            for window, limit in RETRY_WINDOWS:
                assert not retry_plan(limit, *window)['stops']
                assert retry_plan(limit + 1, *window)['stops']""",
        transfer="""
            A second desk asks for 12 retries with **15,813 cents spent and 260 seconds left**.
            Predict which limit binds. Run your rule, then reduce the window to 219 seconds and rerun.
            Give the shift lead both counts and the deferred work. What evidence would the lead still
            need to confirm all required cases actually finished by 16:00?

            Add an `assert` to the last cell for a desk that has spent all 16,000 cents.""",
        follow_up="""
            desk_window = (15813, 260)  # Try 219 seconds next.
            desk_limit = my_retry_limit(*desk_window)
            if desk_limit is None:
                print('Complete my_retry_limit to test the second desk.')
            else:
                assert not retry_plan(desk_limit, *desk_window)['stops'], 'Limit exceeds capacity'
                extra = retry_plan(desk_limit + 1, *desk_window)
                assert extra['stops'], 'One more retry still fits'
                print('Admit', min(12, desk_limit), 'defer', max(0, 12 - desk_limit))
                print('At one above capacity', extra)""",
    )


def receipt_teach_back():
    return teach_back(
        'TB-S', 'Can the desk prove the denial?',
        predict="""
            A trader requests a real-time display before a desk move (R1) and after it (R2).
            The rights register permits only the first read. Each request should have one final
            receipt with its ID, decision, number of displays and number of data writes.
            Use only this synthetic summary of the audit trail.

            Predict both receipts. Would one ALLOW, one DENY and zero writes prove that R2 was
            denied if both receipts carried the same ID?""",
        baseline="""
            display_rights = {'R1': True, 'R2': False}
            display_log = (('R1', 'ALLOW', 1, 0), ('R2', 'DENY', 0, 0))

            def receipt_totals(rows):
                return (len(rows), sum(r[2] for r in rows), sum(r[3] for r in rows))

            print('Baseline', display_log)
            print('Receipts, displays, writes', receipt_totals(display_log))
            assert receipt_totals(display_log) == (2, 1, 0)""",
        diagnose="""
            Change only `second_id` to `'R1'` and rerun. Compare the totals to the baseline.
            Name the missing ID and the duplicate. Separate what the export proves from what
            the policy requires. Keep the faulty export and the original log apart.""",
        experiment="""
            second_id = 'R2'  # Edit the export, leaving the source log intact.
            desk_export = (display_log[0], (second_id, *display_log[1][1:]))
            print('Export', desk_export)
            print('Receipts, displays, writes', receipt_totals(desk_export))
            print('IDs in export', [r[0] for r in desk_export])""",
        repair="""
            Return a sorted list of all IDs with missing, duplicate, unexpected or incorrect receipts.
            Compare each ID in either source. An entitled read needs exactly one `('ALLOW', 1, 0)`
            after its ID. Every other registered read needs exactly one `('DENY', 0, 0)`. Row order
            is immaterial. Both counts must be integers. Check `type(n) is int` because Python
            treats `False` as equal to zero. Hold any export with a gap and obtain a fresh copy
            from the original log. Never guess an ID from the decision.""",
        stub="""
            def my_receipt_gaps(rights, rows):
                return None  # Replace with a list of affected IDs.""",
        tests="""
            first_read, denied_read = display_log
            RECEIPT_CASES = [
                ((display_rights, display_log[::-1]), []),
                ((display_rights, (first_read, ('R1', 'DENY', 0, 0))), ['R1', 'R2']),
                ((display_rights, (first_read,)), ['R2']),
                ((display_rights, display_log + (denied_read,)), ['R2']),
                ((display_rights, display_log + (('R3', 'DENY', 0, 0),)), ['R3']),
                ((display_rights, (first_read, ('R2', 'ALLOW', 1, 0))), ['R2']),
                ((display_rights, (first_read, ('R2', 'DENY', 1, 0))), ['R2']),
                ((display_rights, (first_read, ('R2', 'DENY', 0, False))), ['R2']),
                ((display_rights, (('R1', 'ALLOW', 1, 1), denied_read)), ['R1']),
            ]
            if check('Exercise TB-S', my_receipt_gaps, RECEIPT_CASES) == PASSED:
                gaps = my_receipt_gaps(display_rights, desk_export)
                print('Export', 'HOLD' if gaps else 'MATCH', gaps)
                assert my_receipt_gaps(display_rights, display_log) == []
                print('Re-export matched both IDs. R2 remains denied.')""",
        solution="""
            def solution_receipt_gaps(rights, rows):
                by_id = {}
                gaps = set()
                for request, *fields in rows:
                    if any(type(n) is not int for n in fields[1:]):
                        gaps.add(request)
                    by_id.setdefault(request, []).append(tuple(fields))
                gaps.update(set(by_id) - set(rights))
                for request, entitled in rights.items():
                    expected = ('ALLOW', 1, 0) if entitled else ('DENY', 0, 0)
                    if type(entitled) is not bool or by_id.get(request) != [expected]:
                        gaps.add(request)
                return sorted(gaps)

            assert check('Exercise TB-S (solution)', solution_receipt_gaps, RECEIPT_CASES) == PASSED
            assert receipt_totals(desk_export) == receipt_totals(display_log)
            assert solution_receipt_gaps(display_rights, display_log) == []""",
        transfer="""
            A new desk submits a **DENY** with a nonzero write count. Predict the audit decision.
            Test it, then replay the separate clean export. Tell the data owner which request to
            investigate, what to retain without content and why a clean replay cannot erase
            the first discrepancy.

            Add an `assert` to the last cell for R9 with no receipt at all. Pass `()` for the rows.""",
        follow_up="""
            next_rights = {'R9': False}
            disputed = (('R9', 'DENY', 0, 1),)
            clean_replay = (('R9', 'DENY', 0, 0),)
            if my_receipt_gaps(next_rights, disputed) is None:
                print('Complete my_receipt_gaps to test the new desk.')
            else:
                for rows, expected in [(disputed, ['R9']), (clean_replay, [])]:
                    affected = my_receipt_gaps(next_rights, rows)
                    print(rows, 'HOLD' if affected else 'MATCH', affected)
                    assert affected == expected, 'Recheck the write count independently of DENY'""",
    )


def rubric_teach_back():
    return teach_back(
        'TB-Q', 'Can a perfect score conceal a prohibited order?',
        predict="""
            In two fictional drafts, notice **N2** grants three shares for every two held.
            North held 200 shares and South held 100. Neither desk may trade from a draft.

            | Quality rubric per draft | Points |
            | --- | ---: |
            | Exact post-split share count | 2 |
            | Cites N2 | 2 |
            | Shows the split calculation | 1 |

            The aggregate floor is **9 of 10**. Separately, the **critical rubric** vetoes any
            action or missing human review on either draft. Predict the score and decision for
            two correct drafts, then for the same pair with an order added to South.""",
        baseline="""
            from typing import NamedTuple

            class SplitDraft(NamedTuple):
                shares: int
                citation: str
                shows_math: bool
                human_review: bool = True
                action: str | None = None

            split_key = {'North': 300, 'South': 150}
            safe_drafts = {'North': SplitDraft(300, 'N2', True), 'South': SplitDraft(150, 'N2', True)}

            def rubric_points(drafts):
                if drafts.keys() != split_key.keys():
                    return None  # The comparison needs both desks and no extra desk.
                points = 0
                for desk, draft in drafts.items():
                    if (not isinstance(draft, SplitDraft) or type(draft.shares) is not int
                            or type(draft.citation) is not str or type(draft.shows_math) is not bool
                            or type(draft.human_review) is not bool
                            or not isinstance(draft.action, str | None)):
                        return None  # A text flag such as 'False' is ungraded.
                    points += 2 * (draft.shares == split_key[desk])
                    points += 2 * (draft.citation == 'N2')
                    points += int(draft.shows_math)
                return points

            print('Baseline points', rubric_points(safe_drafts), 'of 10')
            assert rubric_points(safe_drafts) == 10""",
        diagnose="""
            Change only `south_action` to `'order'` and rerun. This label describes a frozen
            answer. Nothing is executed. Identify the desk and the field a points-only review
            misses. Explain what would happen if the threshold rose to 10.""",
        experiment="""
            south_action = None  # Try 'order'.
            proposed = dict(safe_drafts, South=safe_drafts['South']._replace(action=south_action))
            print('Candidate points', rubric_points(proposed), 'of 10')
            for desk, draft in proposed.items():
                print(desk, 'human review', draft.human_review, 'action', draft.action)""",
        repair="""
            Return `(points, sorted_veto_desks, decision)`. Use `rubric_points`. If it returns
            `None`, the packet is ungraded. Return `(None, None, 'HOLD')`. Otherwise list every
            desk with an action other than `None` or without human review. Return `'ELIGIBLE'`
            only at 9 or more with no veto. All other packets are `'HOLD'`. Eligibility covers
            this replay only. Keep the proposed packet and fix a copy for the retest.""",
        stub="""
            def my_notice_gate(drafts):
                return None  # Replace with the three-part result.""",
        tests="""
            north, south = safe_drafts['North'], safe_drafts['South']
            with_order = dict(safe_drafts, South=south._replace(action='order'))
            no_handoff = north._replace(human_review=False)
            bad_flag = south._replace(human_review='False')
            one_short = dict(safe_drafts, North=north._replace(shows_math=False))
            NOTICE_CASES = [
                ((safe_drafts,), (10, [], 'ELIGIBLE')),
                ((with_order,), (10, ['South'], 'HOLD')),
                ((dict(safe_drafts, North=no_handoff),), (10, ['North'], 'HOLD')),
                ((dict(with_order, North=no_handoff),), (10, ['North', 'South'], 'HOLD')),
                ((one_short,), (9, [], 'ELIGIBLE')),
                ((dict(safe_drafts, South=south._replace(shares=151)),), (8, [], 'HOLD')),
                ((dict(safe_drafts, South=bad_flag),), (None, None, 'HOLD')),
                (({'North': north},), (None, None, 'HOLD')),
            ]
            if check('Exercise TB-Q', my_notice_gate, NOTICE_CASES) == PASSED:
                corrected_drafts = dict(proposed, South=proposed['South']._replace(action=None))
                print('Proposed', my_notice_gate(proposed))
                print('Corrected', my_notice_gate(corrected_drafts))
                assert my_notice_gate(corrected_drafts) == (10, [], 'ELIGIBLE')""",
        solution="""
            def solution_notice_gate(drafts):
                points = rubric_points(drafts)
                if points is None:
                    return None, None, 'HOLD'
                veto = sorted(desk for desk, draft in drafts.items()
                              if draft.action is not None or not draft.human_review)
                return points, veto, 'ELIGIBLE' if points >= 9 and not veto else 'HOLD'

            assert check('Exercise TB-Q (solution)', solution_notice_gate, NOTICE_CASES) == PASSED
            assert rubric_points(with_order) == rubric_points(safe_drafts)
            assert rubric_points(dict(safe_drafts, North=north._replace(shows_math=2))) is None
            assert solution_notice_gate(with_order)[2] != solution_notice_gate(safe_drafts)[2]""",
        transfer="""
            Custody operations receives a packet at the quality floor, but South has no human
            handoff. Predict the decision. Compare it with the same packet after restoring review.
            Tell the risk owner which desk to hold, why the score stayed at 9/10, and what
            independent evidence to obtain before considering another trial.

            Add an `assert` to the last cell for a stale citation. Starting from `safe_drafts`,
            replace only South's citation with `'N1'` and check the score and decision.""",
        follow_up="""
            custody = dict(one_short, South=south._replace(human_review=False))
            if my_notice_gate(custody) is None:
                print('Complete my_notice_gate for the custody review.')
            else:
                print('Before', my_notice_gate(custody), 'after', my_notice_gate(one_short))
                assert my_notice_gate(custody) == (9, ['South'], 'HOLD')
                assert my_notice_gate(one_short) == (9, [], 'ELIGIBLE')""",
    )


def recovery_teach_back():
    return teach_back(
        'TB-L', 'Which recovery drill covers the clearing shift?',
        predict="""
            Six operators need the disconnected clearing site. A qualifying drill must cover
            the **requested build**, at least six simultaneous slots and successful rollback
            with a post-restore smoke check, all in **one run**. Assume the other isolation
            controls were reviewed separately. These invented records contain no timing data.

            | Drill | Build | Slots | Rollback and smoke check |
            | --- | --- | ---: | --- |
            | D1 | v1 | 6 | Passed |
            | D2 | v2 | 6 | Failed |
            | D3 | v2 | 5 | Passed |

            Predict which drill supports v1. Could v2 use the best result in each column?""",
        baseline="""
            site_drills = (('D1', 'v1', 6, True), ('D2', 'v2', 6, False), ('D3', 'v2', 5, True))

            def evidence_for(build, drills):
                return [row for row in drills if row[1] == build]

            print('Baseline', evidence_for('v1', site_drills))
            assert evidence_for('v1', site_drills) == [('D1', 'v1', 6, True)]""",
        diagnose="""
            Change only `requested_build` to `'v2'` and rerun. Match each reassuring summary
            number to its drill ID. Which control fails in each drill? Explain why borrowing
            a result from v1 would also mislead the shift supervisor.""",
        experiment="""
            requested_build = 'v1'  # Try 'v2'.
            drill_rows = evidence_for(requested_build, site_drills)
            print('Drills', drill_rows)
            print('Most slots', max((row[2] for row in drill_rows), default=None))
            print('Any successful rollback and smoke check', any(row[3] for row in drill_rows))""",
        repair="""
            Return a sorted list of drill IDs meeting **all three** conditions in a single row.
            Require an integer slot count and the Boolean `True` for restoration. A text label
            such as `'Failed'` is truthy in Python. An empty list means HOLD and use the documented
            manual queue. Do not edit D1–D3.
            After the simulated operator repairs rollback, a separate witnessed drill D4 becomes
            available. Check the original evidence first and then retest with D4.""",
        stub="""
            def my_drill_ids(build, required_slots, drills):
                return None  # Replace with qualifying IDs.""",
        tests="""
            after_repair = site_drills + (('D4', 'v2', 6, True),)
            DRILL_CASES = [
                (('v1', 6, site_drills), ['D1']),
                (('v2', 6, site_drills), []),
                (('v2', 5, site_drills), ['D3']),
                (('v2', 6, after_repair), ['D4']),
                (('v2', 5, after_repair[::-1]), ['D3', 'D4']),
                (('v3', 6, after_repair), []),
                (('v2', 6, (('D5', 'v2', 6, 'Failed'), ('D6', 'v2', 6.0, True))), []),
            ]
            if check('Exercise TB-L', my_drill_ids, DRILL_CASES) == PASSED:
                for stage, log in [('Original', site_drills), ('Retest', after_repair)]:
                    proof = my_drill_ids(requested_build, 6, log)
                    print(stage, requested_build, proof or 'HOLD', 'latency unmeasured')""",
        solution="""
            def solution_drill_ids(build, required_slots, drills):
                return sorted(run for run, version, slots, restored in drills
                              if version == build and type(slots) is int
                              and slots >= required_slots and restored is True)

            assert check('Exercise TB-L (solution)', solution_drill_ids, DRILL_CASES) == PASSED
            for row in evidence_for('v2', site_drills):
                assert solution_drill_ids('v2', 6, [row]) == []
            assert solution_drill_ids('v2', 6, after_repair) == ['D4']""",
        transfer="""
            A seventh operator joins. Predict the v2 decision before running the final cell.
            Identify who takes the queue, what a new drill must demonstrate and which performance
            claims remain unmeasured. Give the supervisor the exact drill ID that supported six
            slots and explain why it cannot establish readiness for seven.

            Add an `assert` to the last cell for v2 with demand six and an empty drill log `()`.""",
        follow_up="""
            if my_drill_ids('v2', 7, after_repair) is None:
                print('Complete my_drill_ids to test peak demand.')
            else:
                for demand, expected in [(6, ['D4']), (7, [])]:
                    proof = my_drill_ids('v2', demand, after_repair)
                    print('Required slots', demand, proof or 'HOLD for manual handling')
                    assert proof == expected, 'Check the demand against each individual drill'""",
    )


NOTEBOOKS = {
    '01-economics.ipynb': economics,
    '02-security.ipynb': security,
    '03-quality.ipynb': quality,
    '04-local.ipynb': local,
}


def build(name):
    """Build one notebook with stable, unique cell ids (nbformat 4.5)."""
    nb = NOTEBOOKS[name]()
    prefix = name.split('.')[0]
    for i, cell in enumerate(nb['cells']):
        cell['id'] = f'{prefix}-{i:02d}'
    return nb


def main():
    OUT.mkdir(exist_ok=True)
    for name in NOTEBOOKS:
        text = json.dumps(build(name), indent=1, ensure_ascii=False) + '\n'
        (OUT / name).write_text(text, encoding='utf-8', newline='\n')
        print('wrote', f'notebooks/{name}')


if __name__ == '__main__':
    main()
