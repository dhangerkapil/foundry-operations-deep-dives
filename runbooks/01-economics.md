# 01 · Foundry Economics & Optimization

**Instructor copy.** A surveillance desk can spend ten cents per correct, timely summary. Which route survives an extra retry? Ask product owners, engineers and FinOps analysts to defend a route, name the first stop condition and show who takes the queue. All rates, volumes and timings are fictional.

## Choose one route

| Session | Teaching time | What the table hands back |
| --- | --- | --- |
| [Capital markets notebook](../notebooks/01-economics.ipynb) with [instructor slides](../slides/01-economics.pptx) | About 60 min | Three route choices, a reconciled ledger and remaining headroom |
| [Workshop clinics](../index.html#workshop) | 20 min each | Three votes and a defense of one decision |
| [Banking benchmark](../index.html#economics) | 240 min | Cost per timely correct case, capacity choice and budget response |
| [Economics pilot](../index.html#pilot) | 180 min | The same decision using E01, E02, E03, E05, E06 and E08 only |

Start anywhere. The pilot shares completion marks with the full route. Keep clinics and the notebook separate from core hours. Allow 15 minutes for readiness and add breaks between hours. These are planning time boxes. Rehearse with your group before committing to a delivery schedule.

## Before showing results

1. Extract the complete workshop package. Open [index.html](../index.html) in a browser and work in the folder containing it. A clinic only needs the local browser. For Python work, use Python 3.11+ with assertions enabled. The standard library suffices offline. Leave accounts, model services and downloads out of class.
2. Privately run the checks below on an untouched copy. Expect passing tests and an `ok` summary with 26 code cells, 5 worked checks passed and 5 learner exercises pending. A blank learner cell is expected. A failed solution stops the lab.
3. For anyone taking the banking benchmark, open [Review four AI responses](../index.html#calibrate) **before** learner tests, replays or answer keys. Collect four independent paper votes and reasons for Q04 before revealing anything. Count that panel once in Quality calibration. If already exposed, mark the votes as practice.
4. Give each table a [decision worksheet](../decision.md). Assign an operator, an independent reviewer and a budget owner. Have partners swap after the first replay. Ask for the unit, deadline and stop rule before each run. Keep the answer key off the shared display.

```powershell
python --version
python -B -m unittest discover
python -B -m markets.run_notebooks 01-economics.ipynb
```

## Capital markets lab · 60 minutes

Open `notebooks/01-economics.ipynb` in a working copy with a local Python kernel. Follow the cells in order. Pause at each learner function, run the learner check, then uncover the solution. Slides 5 and 7 contain worked answers. Slide 8 rehearses one failure on purpose. Take predictions before projecting each case or its solution. Without Jupyter, use the runner above for verification and the following command to show the cell results after paper predictions.

```powershell
python -B -c "from markets.run_notebooks import execute; execute('01-economics.ipynb', quiet=False)"
```

| Elapsed min | Slides | Prompt and instructor checkpoint |
| --- | --- | --- |
| 00–05 | 1–3 | Set the deadline and mandatory controls before ranking by cost. Keep integer cents and inclusive limits. Require a human to act. |
| 05–20 | 4–5 | Score 1,000 alerts. Only two-stage gets 20/20 priority escalations within 60 seconds **and** meets the ceiling. Work exercises 1–2. |
| 20–35 | 6–8 | Reconcile 800 breaks by 16:00. Price a partly idle shift and ask if the passing option can absorb another retry. Work exercises 3–4 for seven minutes, then run the three-minute rehearsal loop below as the debrief. |
| 35–43 | 9 | Require 600 cited digests by 06:00. The blend finishes at 05:58 for USD 70 + 65 + 15 = 150. Name the fallback owner. |
| 43–53 | 10 | Predict the four control outcomes below. Show the apparently affordable large model and ask for the attempt log. |
| 53–57 | 11 | Raise research checks from USD 15 to 16. The blend reaches 151, so HOLD. Restore 15 and reproduce the 150 boundary. |
| 57–60 | 12–13 | Record one rejected option per case, who owns spend and what must be tested at peak. Use the final minute for the routing question in E01. |

### Rehearsal loop · slide 8 · 3 minutes inside 20–35

Use this as the structured debrief for the exercise. It replaces the free-form debrief, so the segment keeps its time. Predict on paper first, break one function on purpose, repair it and prove the repair.

| Moment | Learner move | Evidence to see |
| --- | --- | --- |
| Predict | Everyone writes the bill for a 7.25-hour reserved shift at 1,800 cents an hour. | 14,400 cents. Expect some to say 13,050. |
| Break | One pair returns `round(rate_cents * hours)`. | The check stops: `(1800, 7.25)` expected 14400, got 13050. |
| Repair | Bill every started hour: `rate_cents * ceil(hours)`. | Idle reserved time is still paid. |
| Verify | Rerun the check, then worked solution 3. | `Exercise 3: PASSED (3 checks)`, and the solution matches `econ.reserved_cost`. |
| Transfer | Write the billing rule and its owner on the worksheet. | The same table asks how many retries fit before 16:00 in exercise 4. |

Rehearsal friction: a wrong answer raises `AssertionError` at the check and stops Run All, so later cells, including the worked solution, do not run. Read the mismatch aloud as evidence. To read ahead, reset the body to `return None`; the check then reports NOT ATTEMPTED and the notebook keeps running.

**Optional teach-back TB-E · 15 extra minutes.** In a working copy of notebook 01, find **Optional teach-back**. Predict (2 min), diagnose (4), repair and assert (6), then switch roles and defend the evidence (3). Compare budget to remaining seconds. Does one more attempt fit? Keep an untouched copy for readiness checks. In the [browser clinic](../index.html#case/surveillance), use **Stress test** after **Compare with worked example** during the existing eight-minute debrief. It is a separate fixture.

**Board export (optional, outside the session clock).** Open the [decision board](../index.html#capstone) and use the Economics card, which opens on `invented`. Change one selector at a time, then select **Download decision brief** to save `trial-decision.md`. Swap briefs with a partner and reproduce one result from the kit. The board is a synthetic replay: it records evidence, not approval.

### Instructor answers

1. **Unit cost over the full ledger.** Return `Fraction(total_cents, qualified)` when the count is positive, otherwise `None`. Two-stage costs 9,200 / 950 cents, about USD 0.0968 each. The large option costs 10,200 / 980 cents, about USD 0.1041. Compare before rounding.
2. **Headroom under a unit-cost ceiling.** Multiply allowed cents by qualifying items, then subtract the full bill. Two-stage leaves 300 cents. The large option gives −400 cents, a breach.
3. **Reserved capacity billing.** Use `rate_cents * ceil(hours)`. At 1,800 cents per hour both 7.25 and 8 hours cost 14,400 cents. Add USD 20 review to reach 164. Zero hours costs zero.
4. **Retry headroom.** Use `max(0, (budget_cents - spent_cents) // retry_cents)`. Four hundred cents buy 23 retries at 17 cents, with nine cents left. At or over budget the answer is zero. Verify the five remaining minutes independently.

**Reconciliation drill.** Require HOLD for a reported 9,800 cents against 10,200 in line items, zero successes with undefined unit cost, automated actions, and an untested seven-hour research window. In the separate hidden-retry demonstration the omitted USD 4 makes USD 98 / 980 appear to pass at exactly ten cents. The reviewer must match the attempt log to the ledger, restore the missing charge and reject that route.

## Four independent clinics · 20 minutes each

Read the rule for three minutes, score all three options independently for nine, then select **Compare with worked example** and defend the result for eight. Read the keys left to right in option order. Record the transfer answer before leaving the page, as the selections reset.

| Clinic | Key | Decisive evidence and transfer |
| --- | --- | --- |
| [Trade surveillance](../index.html#case/surveillance) | HOLD / PASS / HOLD | Small misses one priority item. Two-stage has USD 3 left. The large route exceeds budget after retries. Recheck priority recall at peak. |
| [Post-trade breaks](../index.html#case/breaks) | PASS / HOLD / HOLD | Pay as you go costs USD 156 by 15:55. Reserved costs 164. Batch leaves 40 late. The 24th retry would cost four cents too much. |
| [Overnight research](../index.html#case/research) | HOLD / PASS / HOLD | Deferred delivers 590/600. The blend costs USD 0.25 each. Eight reserved hours plus checks cost 156. Seven cost 138, with timing and citations still unproven. |
| [Catastrophe claims](../index.html#case/claims) | PASS / PASS / HOLD | At least 95 of 100 by 17:00 at USD 1 or less. 96/96 and 70/95 fit. 99/98 fails. Cap review at USD 98 − 88 − 6 = 4 and recheck accuracy. |

## Banking benchmark · 240 minutes

Each lab takes 30 minutes. Use five to predict, 16 to run and vary, six to reconcile and three to record. Keep [cases.json](../cases.json) read-only. Track each case through every attempt. The first eligibility decision, the per-case simulation and the capacity worksheet answer different questions.

For the pilot run E01 at 00–30, E02 at 30–60, E03 at 60–90, E05 at 90–120, E06 at 120–150 and E08 at 150–180 minutes. The headings below show the full route clock.

### E01 · 00–30 min · Screen the route

Ask which queue can receive each dispute. D01 is USD 42, posted plus pending, with settlement to verify. D02 needs the record because its amount is unknown. D03 is USD 18 with an unconfirmed reversal, requiring reconciliation. Send invalid labels to staff. Never approve a transaction.

```powershell
python -B economics.py --scenario baseline
python -B -c "import economics as e; print(e.eligibility('structured-routing', region=True, policy=True))"
```

The [17 November 2026 Ignite announcement](../SOURCES.md) motivates a structured routing trial for Microsoft-Decision-1.1. HOLD for missing regional availability, policy and evaluation. The second check still lacks evaluation. Ask the product owner to verify current version, boundary and matched accuracy, latency and cost before a routing trial. The two simulated rate cards are fictional.

### E02 · 30–60 min · Reconcile costs

Run `python -B economics.py --scenario baseline` again. Mark the last response per case and sum all attempts. Require status 200, the correct amount and follow-up, and no more than 2,000 ms including backoff. For each attempt price fresh inputs, cached inputs and outputs at USD 4, 1 and 12 per million. Fresh inputs exclude cached tokens.

| ID | Attempt time in ms | Model cost in USD | Explain the count |
| --- | --- | --- | --- |
| D01 | 900 | 0.004000 | 600 fresh, 400 cached and 100 output |
| D02 | 300 + 1,500 | 0 + 0.003200 | One throttle, then one success with unknown amount |
| D03 | 1,300 | 0.004800 | One success, still awaiting human reconciliation |

Add one USD 0.000200 lookup per distinct case. The model costs 0.012000. Total 0.012600 divided by **three** good cases gives 0.004200. Four attempts would give a misleading 0.003150. Hosting, storage, evaluation and human handling remain unpriced here.

Run `python -B economics.py --scenario paid-retry`. The 503 with 400 fresh tokens adds 0.001600, giving 0.014200 / 3 ≈ 0.004733. HOLD an unexplained charge or missing case.

### E03 · 60–90 min · Change one input

Run `python -B economics.py`. Ask the group to rank cold, baseline, trim and route by unit cost on identical IDs. Their respective totals are USD 0.016200, 0.012600, 0.010200 and 0.011000. All deliver 3/3 at 1,800 ms p95. Trim saves 19.05% against baseline and wins at 0.003400 per good case. Test combined changes separately.

Compare `python -B economics.py --scenario route` with `python -B economics.py --scenario invented`. Replacing D02 unknown with zero drops the denominator to two despite unchanged cost. HOLD at 0.005500. Revert the change and verify all three facts again.

### E04 · 90–120 min · Find the cache threshold

```powershell
python -B economics.py --scenario cold
python -B -c "import economics as e; print(e.replay(e.replace(r, cached=r.cached//2) for r in e.BASE)['unit'])"
```

Let `h` be the hit fraction of 1,200 eligible input tokens. The total in USD is `0.016200 − 0.003600 × h`. The midpoint gives 4,800 micro-USD per case. A target of 0.004800 needs at least 50% hits, or 75% with a 0.000900 write charge for each set using cache. With zero hits budget 0.005400 per case. HOLD a savings claim until prefix eligibility, hit rate and write fees are verified.

### E05 · 120–150 min · Defend the deadline

```powershell
python -B economics.py --scenario burst
python -B economics.py --scenario baseline --deadline 1799
python -B economics.py --scenario baseline --deadline 1800
python -B economics.py --scenario all-late
```

Sort case durations including late observations. Nearest-rank p95 selects the third of 900, 1,300, 1,800 ms. Only the 1,800 limit passes of the two tested. One HTTP 429 affects 1/4 attempts and 1/3 cases. Allow at most one retry if it fits. D02 has 1,700 ms left at the usual deadline. A 2,700 ms retry takes the case to 3,000 ms. Burst yields 2/3 at USD 0.006300, HOLD. All late retains the USD 0.012600 bill with **undefined** unit cost. Route timeouts to staff.

### E06 · 150–180 min · Choose capacity

```powershell
python -B economics.py
python -B economics.py --sets 1000 --batch-hours 36
python -B economics.py --sets 1400 --spill 0
```

One set is three new cases with the baseline mix. Pay as you go (PAYG) costs USD 0.012600 per set. Provisioned throughput (PTU) costs USD 9 per deployed hour, even idle, plus lookups on served sets. It covers 1,200 sets here, then charges PAYG model rates on up to 300 overflow sets. At 750 sets both cost 9.45. At 1,000, compare 12.60 to 9.60. Batch costs 6.60 for an asynchronous report only. At 36 hours it misses the 30-hour deadline.

At 1,400 without spill, 200 sets or 600 cases wait. At 1,600 with normal spill, 100 sets wait. Queued work is unpriced. HOLD incomplete service and ask operations to use staffed intake. Require peak latency evidence before a commitment.

### E07 · 180–210 min · Stress the shift

```powershell
python -B economics.py --sets 0
python -B economics.py --sets 1000
python -B economics.py --sets 1400
python -B economics.py --sets 1600 --spill 100
```

Build a shift with six idle hours plus the 1,000 and 1,400 hours. Sum the hourly rows. PAYG costs USD 30.24 and PTU costs 54 + 9.60 + 12.24 = 75.84. Base utilization is 2,200 / 9,600 = 22.92%. Compress the peak into ten minutes for 560 attempts and 462,000 metered tokens per minute. Quota remains unknown. The last command queues 300 sets, so operations must pause or hand off 900 cases.

### E08 · 210–240 min · Call the budget owner

```powershell
python -B economics.py --sets 1000 --budget 300
python -B economics.py --sets 1000 --budget 400
python -B -m unittest test_economics
```

For one 1,000-set window a day over 30 days, expect 90,000 assumed good cases. The baseline forecast is USD 360 model + 18 lookups = 378. That triggers the 300 alert. The 400 threshold changes only the alert. Calculate trim separately at 306 and always-on PTU at 6,498. Keep PAYG as the intermittent reference. Disputes FinOps reconciles meters daily, operations pauses optional reports, and the product owner reverts any quality or deadline regression. HOLD the spend decision pending budget review and passing tests.

## Recover, assess and close

- **No network or projector.** Stay with the local package. Without Python, read the E02 table aloud, have pairs compute the bill, then make every case late. Collect the unchanged total, missing denominator and human fallback. Mark tabletop and execution unverified.
- **Missing imports, saved output or unexpected result.** Return to the folder with `index.html` and restore an untouched package. The runner takes only the notebook filename. Recheck units, flags and scenario. Rerun the failed command, baseline and all-late independently. If any control fails, preserve the case ID and reason, hold delivery and send the discrepancy to the facilitator.
- **Score the handoff.** Give one point each for command and variant, reconciled denominator, negative-control verdict, and owner with dated next check. For a clinic use case link and option, policy evidence, reasoned vote, and owner with next check. Require 4/4. A defensible HOLD can earn full credit. Missing evidence blocks a recommendation.
- **Close in 60 seconds.** Have another table repeat one negative control without the key. Ask for what changed, what remains unknown and who checks it. At day 30 repeat the same demand window. At day 90 compare timely correct cases, unit cost and 429 share at matched load.
- **Clean up.** Close the kernel, discard working copies and temporary worksheets after retaining only the agreed synthetic decision record. Use [FAQ → Reset progress](../index.html#faq) on shared devices and check that lesson marks cleared. The offline replay creates no cloud resources.

## Advanced facilitation · 330 minutes outside the core

Use the core deck to frame cost per timely success. Switch to the notebook hub for the rest. Pair a desk owner with a capacity planner. Use fictional rates throughout, never a purchase recommendation.

1. **06–07, 130 min.** Hide the solution. Assign separate tally sheets for input, reuse, output and retries. Swap sheets; an unpriced failed attempt invalidates the result. Compare quality and timeliness at fixed volume. Require a named failure that makes a cheaper route ineligible.
2. **08–09, 125 min.** Plot arrival versus completion order. Stress a burst and a late batch; separate waiting from service time. Ask which assumptions require a real load test. Never translate the simulation into a guaranteed PTU count.
3. **10, 75 min.** Run a limited traffic change, introduce a cost or quality fault and identify the first stop signal. Compare fallback quality before restoring traffic. An alert alone is not a blocking control.

Collect a cost ledger, rejected alternative, deadline miss count and stop/restart owner. For remediation replay the same arrivals; changing traffic and model together is not a controlled retest. Transfer to 36: explain the change from 8.5 to 17/3 cents per useful draft without changing total spend.

## Optional monthly AI spend review · outside core hours

[Open the browser exercise](../index.html#portfolio) · [Record evidence](../decision.md) · [Source map](../NAVIGATOR.md)

Start with the 25-minute token lab, then spend 35 minutes on the monthly review. Hand the same evidence from an analyst to a budget holder. Require $1,330 metered versus $1,280 prepaid at expected demand, and a hold until scope and ownership agree. The 500-credit discrepancy is a unit difference, not a currency adjustment. Finish with 06 for attribution, 07 for follow-up cost and 10 for a funding comparison. Ask which demand observation would reverse the choice.
