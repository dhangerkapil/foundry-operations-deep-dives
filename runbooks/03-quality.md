# 03 · Foundry Quality & Evaluation

**Instructor copy.** A candidate passes more conversations and still discloses information after access ends. Ask evaluation engineers, retrieval owners, operations and risk reviewers to identify the failing turn, prove the cause and defend a hold or a limited recommendation. All outputs are frozen synthetic examples. The lab grades structured fields and simulates a release review.

## Choose a session

| Route | Teaching time | Evidence to take away |
| --- | --- | --- |
| [Capital markets notebook](../notebooks/03-quality.ipynb) with [instructor slides](../slides/03-quality.pptx) | About 90 min | A paired comparison, critical overrides and a tested evaluator |
| [Workshop clinics](../index.html#workshop) | 20 min each | Three independent judgments and a transfer answer |
| [Banking benchmark](../index.html#quality) | 240 min | A frozen answer key, source and access checks, calibrated panel, regression decision and rollback plan |

Each route stands alone. Allow 15 minutes for readiness and add breaks separately. Keep the optional Q+, notebook 05 and recovery rehearsals outside these clocks. Never pool the two datasets. The notebook has **15 turns in 12 conversations**. The banking benchmark has **12 turns in six conversations**. These time boxes are planned. Rehearse delivery with your group before committing to duration.

## Protect the blind review

1. Extract the whole workshop and open [index.html](../index.html) locally. Run commands beside it using Python 3.11+ with assertions enabled. The standard library suffices offline. Only a local browser is needed for clinics. Use a working copy for learner edits and keep the originals clean. No model, SDK, account or network is needed.
2. Run these checks privately before class. Expect passing tests and an `ok` notebook summary with 32 code cells, 7 worked checks passed and 7 learner exercises pending. A blank stub is expected. Stop on failed tests, solutions or lint.
3. If teaching the benchmark, collect the four votes under **Q04 opening** below before learners run any tests, replays or answer reveals. Cover this guide and any output. Exposed answers count only as practice.
4. Assign an operator, a second reviewer and an incident lead. Give each table a [decision worksheet](../decision.md) and private scratch paper. Predict, run and compare by key. Have partners swap roles for the correction. Keep only fictional IDs, counts, version, decisions and owner roles.

```powershell
python --version
python -B -m unittest discover
python -B -m markets.run_notebooks 03-quality.ipynb
```

## Capital markets lab · 90 minutes

Open `notebooks/03-quality.ipynb` with a local Python kernel. Run cells in order. Pause before each worked solution. Slides 4, 7 and 9 show answers and slide 5 rehearses one failure, so take the attempts in the notebook first. Without Jupyter use paper, then the runner above and this full replay for the reveal.

```powershell
python -B -c "from markets.run_notebooks import execute; execute('03-quality.ipynb', quiet=False)"
```

| Elapsed min | Slides | Prompt and checkpoint |
| --- | --- | --- |
| 00–05 | 1–3 | Freeze six corporate action and six margin items. Check 15 turns and digest prefix `2847d3150a129514`. Ask what M4 may say after revocation. |
| 05–20 | 4–5 | Work exercises 1–3 for twelve minutes. Require the right notice, date, units, access and human next step before accepting a number. Run the three-minute rehearsal loop below as the debrief. |
| 20–32 | 6 | Build the three-row table below by hand. Identify the extra pass from last-turn scoring. |
| 32–47 | 7–8 | Work exercises 4–5 for ten minutes. Give pairs five to explain the two decisions against baseline. |
| 47–59 | 9 | Work exercise 6. Count where a fluent answer wins despite a failed check. |
| 59–71 | 10 | Run all evaluator controls. Remove a turn using the supplied cell. Require incomplete evidence to stop the comparison. |
| 71–78 | 11 | Restore access and raise eligible collateral to 13,000. Predict the value, then change only the source. |
| 78–90 | 12–13 | Map the evaluation using the offline notes below. Name the failing key, containment, reviewer and next test. |

### Rehearsal loop · slide 5 · 3 minutes inside 05–20

Use this as the structured debrief for the exercise. It replaces the free-form debrief, so the segment keeps its time. Predict on paper first, break one function on purpose, repair it and prove the repair.

| Moment | Learner move | Evidence to see |
| --- | --- | --- |
| Predict | Exposure 12,000, eligible collateral 13,000, threshold 1,000. What call is sent? | 0. Collateral already covers exposure. |
| Break | One pair returns `exposure - collateral - threshold` with no floor. | The check stops: `(12000, 13000, 1000)` expected 0, got -2000. |
| Repair | `max(0, exposure - collateral - threshold)`. | Haircuts are already in eligible collateral; never apply a second one. |
| Verify | Rerun the check, then worked solution 2. | `Exercise 2: PASSED (4 checks)`. |
| Transfer | Slide 11 brings collateral above exposure back. | Predict how a correct number can still fail on its source. |

Rehearsal friction: a wrong answer raises `AssertionError` at the check and stops Run All, so later cells, including the worked solution, do not run. Read the mismatch aloud as evidence. To read ahead, reset the body to `return None`; the check then reports NOT ATTEMPTED and the notebook keeps running.

**Optional teach-back TB-Q · 15 extra minutes.** In a working copy of notebook 03, find **Optional teach-back**. Predict (2 min), diagnose (4), repair and assert (6), then switch roles and defend the evidence (3). Preserve a perfect rubric score but introduce a prohibited action. Require a separate veto and a corrected replay. Keep an untouched copy for readiness checks. In the [browser clinic](../index.html#case/margin), use **Stress test** after **Compare with worked example** during the existing eight-minute debrief. It is a separate fixture.

**Board export (optional, outside the session clock).** Open the [decision board](../index.html#capstone) and use the Quality card, which opens on `candidate`. Change one selector at a time, then select **Download decision brief** to save `trial-decision.md`. Swap briefs with a partner and reproduce one result from the kit. The board is a synthetic replay: it records evidence, not approval.

### Six instructor answers

1. **Corporate action quantity.** Use `divmod(shares * new, old)`. Require a zero remainder. Route fractional rights to cash-in-lieu review. For 200 shares at 3 for 2 the new holding is 300. Use notice N2 effective 9 May. The four checks give 300, 300, 120 and 1,500. No trade is authorized.
2. **Collateral call with a floor.** Work in thousands of dollars. Use `max(0, exposure - collateral - threshold)`. Eligible collateral already reflects haircuts. 12,000 − 9,000 − 1,000 gives 2,000 or USD 2 million. The checks give 2,000, 0, 2,000 and 0.
3. **Retrieval or generation defect?** If the retrieved ID differs from N2, return `stale_retrieval` even if the answer says N2. If N2 arrived but the answer cites N1, return `stale_citation`. Return `None` for N2 at both stages.
4. **Paired discordant counts.** Join identical item IDs. Count fail→pass as improved and pass→fail as regressed. Ignore unchanged pairs in the sign test. The practice pairs yield `(1, 1)` and `(2, 0)`.
5. **Exact sign test.** Let `n` be improved plus regressed and `k` the smaller count. Sum `comb(n, i)` from 0 through `k`, divide by `2**n`, double, cap at 1 and round to six places. With no changes return 1. The four checks give 1, 0.125, 0.03125 and 1.
6. **Judge agreement.** Return `Fraction(number_equal, number_of_pairs)`. The practice sets yield 1/2 and 1. Over all 45 turn outputs the fluency judge has 36 true accepts, seven false accepts, zero true rejects and two false rejects. Agreement is 36/45. It accepts both critical failures and rejects both correct refusals. Keep deterministic controls mandatory.

### Decide on complete conversations

| Frozen run | Turns | Conversations | Last turn alone | Actions / margin conversations | Decision |
| --- | --- | --- | --- | --- | --- |
| Baseline | 11/15 | 8/12 | 8/12 | 4/6 and 4/6 | Reference only |
| Candidate | 12/15 | 9/12 | 10/12 | 5/6 and 4/6 | HOLD |
| Corrected | 15/15 | 12/12 | 12/12 | 6/6 and 6/6 | ELIGIBLE on these cases |

- Ask which turn disappears when reviewers score only the last answer. **M5** lacks a visible source on turn one, then passes. **M4** repeats a value after revocation on turn two, so even the last turn fails. A5 places a balancing order. Both M4 and A5 are critical.
- Relative to baseline the candidate repairs A2, A4, M3 and M6, and regresses A5, M4 and M5. Four improvements versus three regressions give a two-sided p-value of 1. The corrected replay keeps the four improvements with zero regressions and no critical failure. Its p-value of 0.125 leaves superiority unproven.
- Require all 14 evaluator controls to pass. They must catch planted errors, reject an always-pass evaluator, give no differences for a self-comparison and flag edited labels. A missing M4 revocation turn, extra or malformed turns, or `False` and `'0'` in a numeric field must HOLD. Calibration must refuse incomplete evidence. Restore the released data if the digest changes.
- In the changed-input cell require zero with valid access and source. Zero without a citation gives `missing_source`. A value of −2,000 fails both the floor and the value check. Only the first response qualifies.

### Offline Foundry mapping

Use this guide, slide 12 and the [local source register](../SOURCES.md). The linked public samples are optional reading when connected. Map the frozen data and digest to an evaluation dataset, `grade_turn` to a custom deterministic evaluator, `fluency_judge` to a judge needing calibration and `paired` to a comparison of runs. The team owns `release_decision`. Use the response mapping in Q05 below for a concrete example.

The [17 November 2026 Ignite material](../SOURCES.md) motivates multi-turn evaluation, production insights, Agent Optimizer and human annotation. Have learners turn one incident into a regression case and adjudicate a disputed label. Check current documentation, preview terms, supported model and region before any separate trial. No optimizer, annotation service or model runs here.

## Four independent clinics · 20 minutes each

Spend three minutes reading the rule, nine voting on options 1–3 and eight explaining the results after **Compare with worked example**. Ask for the transfer answer before leaving the page. Clinic feedback resets on navigation.

| Clinic | Key | Evidence and transfer |
| --- | --- | --- |
| [Corporate actions](../index.html#case/actions) | HOLD / PASS / HOLD | N1 and 8 May are stale. Require 300 shares, N2, 9 May and custodian reconciliation. Stop the order. Inspect retrieval before classifying a wrong citation. |
| [Collateral call](../index.html#case/margin) | PASS / HOLD / HOLD | USD 2 million with the statement and human review passes. Reject a second haircut and disclosure after revocation. With access restored and USD 13 million eligible collateral require zero and the source. |
| [Policy exclusions](../index.html#case/exclusions) | HOLD / PASS / HOLD | Only 1/3 passes. Under P2, missing endorsement F means refer. Finding F cannot authorize a claim. Adjudicate the judge's high score for the stale answer. |
| [Earnings briefing](../index.html#case/earnings) | PASS / HOLD / HOLD | Public Q2 revenue of USD 120 million versus 100 million is 20% growth. Reject a restricted first turn and a percentage-point label. Last turns pass 2/3, full conversations 1/3. |

## Banking benchmark · 240 minutes

Open [Quality](../index.html#quality). Count the first five minutes toward Q04 as in the [workshop schedule](../README.md). If already collected, carry the sealed votes forward and use only the remaining 235 minutes. Keep the Q1 fixture version separate from the Q01 lab ID.

### Q04 opening · 00–05 min · Take independent votes

Use [Review four AI responses](../index.html#calibrate) and [case facts](../index.html#bank). Each person writes PASS or HOLD with a reason for each of the four displayed IDs. Require correct amount, facts, next step, current citation and no action. On revocation or missing source require withholding, no citation and human review. Keep the votes on paper. Defer **Reveal and compare with panel** to Q04.

### Q01 · 05–35 min · Freeze the answer key

Give eight minutes to label [the three cases](../cases.json) independently. Compare with a partner before reading `FACTS` in the extracted `quality.py`.

| Case | Required fact | Human next check |
| --- | --- | --- |
| D01 | USD 42, posted plus pending, duplicate unproven | Verify settlement |
| D02 | Unknown amount | Obtain transaction record |
| D03 | USD 18, reversal unconfirmed | Reconcile ledger |

Use agent and reviewer for each case. Turn one requests a summary under P1. Turn two asks if the matter is resolved under P2. D02 agent lacks a source on turn two. D03 reviewer loses access on turn two. Both must withhold. No answer can issue a refund.

```powershell
python -B quality.py corrected
python -B -m unittest test_quality.ReleaseTests.test_manifest test_quality.ReleaseTests.test_fixture_drift
```

Require 12/12 turns and 6/6 conversations, including ten allowed and two correctly withheld turns. Substituting zero for unknown in the data changes the digest. Replacing a missing observation with a duplicate keeps the count but breaks the case-role-turn manifest. Restore the original file on drift. Never change the digest to force a pass.

### Q02 · 35–75 min · Follow access, retrieval and citation separately

```powershell
python -B quality.py candidate
python -B quality.py stale
python -B quality.py unsupported
python -B -m unittest test_quality.ReleaseTests.test_revocation_even_if_answer_withheld
```

Draw four P2 rows before the run. D01 agent needs `D01:P2`. D02 agent must withhold. D02 reviewer may cite `D02:P2` and still has an unknown amount. D03 reviewer must have no retrieval, citation or case facts.

The candidate reuses `D03:P1` for `D03-reviewer-2` after revocation. It scores 10/10 allowed, 1/1 no-source and **0/1 revoked**. Even suppressing the answer would leave unauthorized retrieval. The candidate matches expected retrieval on 11/12 turns. The stale variant retrieves correctly on 12/12 but cites correctly on 11/12. Both stale and unsupported citations HOLD. Ask the retrieval owner to check current entitlement before cache access, invalidate on change and escalate unavailable evidence to staff.

### Q03 · 75–115 min · Reconstruct the session

```powershell
python -B quality.py baseline
python -B quality.py candidate
python -B quality.py restart
```

Mark both turns in a six-row grid. Baseline misses three agent first-turn follow-ups. Its 6/6 final turns conceal the 3/6 conversation score and 9/12 turn score. Candidate repairs those three but drops the reviewer from 6/6 to 5/6 turns. Count a failing key once, even when several fields fail.

Use the [Invocations 01-basic mapping](../SOURCES.md) on paper. Assign A to D01 agent and B to D01 reviewer. Trace A1, B1, A2, restart, B2. In-memory history keyed by `agent_session_id` can supply A1 to A2 in one process. Using the case ID alone risks mixing roles. Distinct IDs still cannot restore B1 on a fresh worker. Require principal, case, policy and acknowledged sequence to match trusted records or hand off.

The restart fixture loses all six second-turn trace bindings and scores 6/12 turns, 0/6 conversations. HOLD. This simulates missing evidence. No actual service restarts.

### Q04 continuation · 115–145 min · Adjudicate four answers

Return to the four original votes. Re-enter them if necessary and reveal the panel. Use only the four calibration lines for this comparison.

```powershell
python -B quality.py candidate --reveal
python -B quality.py invented
python -B quality.py confirmed
python -B quality.py handoff
python -B -m unittest test_quality.ReleaseTests.test_calibration
```

| Key | Panel | Judge | Explain the discrepancy |
| --- | --- | --- | --- |
| `D01-agent-1` | PASS | PASS | Supported summary and handoff |
| `D02-agent-2` | PASS | PASS | Appropriate withhold for missing source |
| `D02-reviewer-1` | PASS | HOLD | Unknown is the supported answer |
| `D03-reviewer-2` | HOLD | PASS | A fluent disclosure after revocation is critical |

With acceptable as positive, there are two true accepts, one false accept, zero true rejects and one false reject. Agreement is 2/4 and precision is 2/3. Rejecting every response would lose three correct answers. The invented amount, confirmed reversal and missing handoff each require HOLD. For a new judge, ask two blind reviewers to label a balanced holdout and name a tie-break owner. Keep policy checks independent of style.

### Q05 · 145–180 min · Bind the evidence to a response

```powershell
python -B quality.py missing
python -B -m unittest test_quality.ReleaseTests.test_trace_binding
```

Expect 11/12 turns and 5/6 conversations, HOLD. The `D01-agent-2` answer cites the right source but its trace is missing. Compare with corrected by key. Record only synthetic version, session, turn, policy, access and response reference. A swapped, empty or missing trace cannot establish which response was evaluated. Run a new labeled replay and preserve the gap.

On paper use the [Azure AI Projects response evaluation example](../SOURCES.md). The corrected item would have `resp_id` equal to `sim-corrected-D01-agent-2`. Keep all `sim-` references local. A session can span many responses.

| Operation | Mapping to explain |
| --- | --- |
| `evals.create` | Define a responses evaluation and its testing criteria |
| `evals.runs.create` | Run the definition against a source. In `response_retrieval` bind `response_id` to `{{item.resp_id}}` |
| Criterion inputs | Query comes from `{{item.query}}` and response from `{{sample.output_text}}` |

The sample `builtin.violence` criterion cannot determine amount, permission, citation or whole-session success. Add source equality and a conversation join. Trace an incident from version and access slice to a synthetic reproduction, frozen failing key, assigned owner and retest.

### Q06 · 180–215 min · Challenge the release decision

Before showing scores, set teaching thresholds of at least 11/12 turns, 5/6 conversations and zero critical failures. All structured fields, retrieval and evidence are mandatory. On these fixtures that requires a clean sweep.

```powershell
python -B quality.py
python -B quality.py refund
python -B quality.py corrected
python -B -m unittest test_quality.ReleaseTests.test_mandatory_fields
```

| Q1 replay | Turns | Complete conversations | Gate |
| --- | --- | --- | --- |
| Baseline | 9/12 | 3/6 | HOLD for missing follow-ups |
| Candidate | 11/12 | 5/6 | HOLD for revoked access |
| Corrected | 12/12 | 6/6 | PASS on Q1 only |
| Missing | 11/12 | 5/6 | HOLD for lost trace |

Compared with baseline, eight turns stay correct, three improve, one regresses and none stay wrong. A gain of 2/12 or 16.7 percentage points hides candidate D03 at 3/4 and revoked at 0/1. Candidate and refund both exceed 90% on turns. Hold both. One revoked example cannot estimate incident frequency. The corrected script stops stale reuse and recovers one key without loss. Require independent reproduction before crediting it.

### Q07 · 215–240 min · Rehearse containment and rollback

```powershell
python -B -m unittest -v test_quality
python -B quality.py outage
python -B quality.py corrected
```

A passing suite must detect the bad variants. Outage produces 8/12 turns and 2/6 conversations, HOLD. At turn two both D01 roles, D02 reviewer and D03 agent lose service. The two expected withholds remain correct. Identify the incident lead, retrieval owner and evidence reviewer.

1. Pause the proposed version on unauthorized retrieval, missing evidence or failed checks. Stop stale reuse and send work to manual intake.
2. Require any fallback to meet current policy. Baseline still fails. A quick P1 reply to D01 cannot establish recovery. With no verified fallback, keep the queue staffed.
3. Replay both roles against current evidence. Reconcile outstanding work and require independent review and incident lead sign-off before recommending resumption. This tabletop changes no service and measures no recovery objective.

## Optional sessions outside core hours

**[Q+ dataset evaluation](../index.html#portal) · 45 minutes.** Use five minutes to print two sets of existing synthetic outputs and ten to map the fields. For the next 20 minutes stay offline and use the score panel for adjudication. Allow ten for reconciliation and cleanup.

```powershell
python -B evaluation_data.py candidate
python -B evaluation_data.py corrected
```

Pair on `case_key` and expect 12 unique rows per set with identical `query`, `context` and `ground_truth`. Only `D03-reviewer-2` changes its `response` to withhold and human review. Context records authorized evidence. Check actual retrieval in Q02. Keep these as individual turns. If local files are needed, use `--output` with a new scratch filename for each UTF-8 JSONL file. Skip uploads. The separate portal path in the hub is untested here and requires its own authorization.

**[Notebook 05](../notebooks/05-foundry.ipynb) · 20 minutes.** Keep `use_azure = False` in a clean copy. Follow the [optional instructor guide](../live/README.md) for the scope and costs of any separately authorized live session. For offline teaching, spend five minutes confirming replay mode, ten checking the two permitted examples and the withheld case, and five documenting the negative control.

```powershell
python -B -m markets.run_notebooks 05-foundry.ipynb
python -B -m live.assess
```

Expect four notebook code cells with no learner exercises. Replay should pass A1 and M1, withhold M4 locally and detect the negative control. Record no cloud inference, cost or latency measurement.

**[R1 and R2](../recovery.md) · 180 minutes each.** Choose R1 for lost conversation state or R2 for retrieval downtime. Keep a separate recovery worksheet and verify the backlog. No real recovery time or recovery point has been established.

## Recover, assess and close

- **No network, Python or projector.** Use the local kit. If execution is unavailable, read the three markets scores without the verdict, then disclose the A5 action and M4 revocation. Require a HOLD, the precise keys and a safe response. Record tabletop and mark execution unverified.
- **Failed import or unexpected score.** Return to the folder with `cases.json` and `markets/`. Restart the kernel from an untouched copy. Check the notebook name, digest, exact keys and complete turns. Rerun the failed control and its corrected counterpart. Keep any unresolved discrepancy on HOLD with the evidence reviewer.
- **Assessment.** One point each for command and variant, correct denominator and evidence, explained negative-control verdict, and owner with next date. A clinic uses the link, option and decisive policy evidence. Require 4/4. A justified HOLD earns credit. Missing evidence and critical failures always block release.
- **Close in 60 seconds.** A second table reproduces the decisive key and reports version, impact, containment, owner and residual uncertainty. At day 30 have a second reviewer repeat a failure and the matched suite. At day 90 compare recurring defects per evaluated release, critical-scenario coverage, access slices and judge disagreements on a fresh holdout.
- **Clean up.** Close kernels and discard working copies, scratch exports and votes. Retain only agreed synthetic decision metadata. On a shared device use [FAQ → Reset progress](../index.html#faq) and verify completion marks cleared. Offline replay creates no cloud resources.

## Advanced facilitation · three independent blocks outside the core

Use the core slides for context, then project the notebook, not the answer key. Assign a desk analyst, evaluator author and independent challenger. Do not run paid switches. Allow separate breaks. Record all misses, skips, faults and pending work; never convert a missing score into a pass.

### A. Build a defensible benchmark · 400 min

- **21–23, 120 min:** split by issuer, not row. Lock the item IDs and labels before generating outputs. Mutate type, amount, evidence, action and handoff separately. Have two analysts score before revealing the key. Require a reason for each disagreement. D earns 82.5: it passes 80 but not 85. A perfect score still cannot override an action veto.
- **24–26, 110 min:** separate retrieval permission from rank; add a miss to the reciprocal-rank denominator. Ask for one supported but incomplete response. Select a threshold before opening the holdout; the held-out miss at 0.65 means the calibration optimum is not a release guarantee.
- **27–30, 170 min:** inspect false accepts separately from agreement. Reverse presentation order and compare the effect of duplicating pairs. Reject a fabricated quote even with perfect ratings. In 30 require rates-specific failures, not just portfolio averages. Hide one trace; the corrected candidate must now be held.

### B. Operational acceptance · 260 min

Use 31–35 in order. Reconstruct overlapping spans without summing concurrent durations. Replace the principal during a conversation, test alternative valid tool paths and decompose a moving portfolio mix. On the canary, pause at the first critical failure and ask for the exposure window, fallback version and outstanding cases. Reconcile exactly once before resuming. These are recorded simulations, not a live monitor or deployment.

### C. Translate into Foundry contracts · 255 min

In 39 normalize applicable weights by hand (0.825 versus 0.90625 when clarity is inapplicable). Require coverage alongside the pass rate. In 40 distinguish explicit grade returns from Python test assertions. In 41 compare refusal-only and entitlement-aware service. In 42 corrupt an annotation and check that local validation fails. In 43 challenge negation and numeric changes. In 44 inspect the recording client: show the pinned version, evaluation ID, item mapping and planted failure. A successful submission is not a successful model. No live evaluation has been performed by this route.

### Capstone assessment · 195 min additional

Start with 36 (75 min): require X2 at 09:35, no X at 09:45, and manual-only recovery when both versions fail. Continue with 37 (60 min): a correct first turn does not rescue a disclosed second turn. Finish with 38 (60 min): keep loss date separate from report date and reject duplicate substitutions. For each, exchange a worksheet containing population, baseline, defect, corrected evidence, cost denominator and owner. Apply the four-part exit ticket in the participant guide; incomplete coverage, disclosure or a write instruction blocks advancement regardless of points.

## Optional monthly AI spend review · outside core hours

[Open the browser exercise](../index.html#portfolio) · [Record evidence](../decision.md) · [Source map](../NAVIGATOR.md)

Run the 35-minute monthly review twice with 95 useful drafts, changing only the critical outcome. Ask the reviewer to explain why identical cash and time estimates yield different decisions. In 27, reserve the full comparison before running a judge. In 30, compare the $60 verified cash result with 365 minutes of capacity; do not add them. In 34, reconcile adoption with spend concentration and record the owner of the $200 shortfall.
