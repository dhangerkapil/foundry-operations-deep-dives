# Foundry Operations Deep Dives

[Open the workshops](https://dhangerkapil.github.io/foundry-operations-deep-dives/) · [Download the complete kit](https://dhangerkapil.github.io/foundry-operations-deep-dives/workshops.zip)

Explore Microsoft Foundry cost optimization, security and governance, evaluation and reliability, and local inference through fictional financial services scenarios. Start with one of 16 short cases or follow a full workshop. All 44 notebooks run offline by default: 01–05 introduce the tools and 06–44 cover advanced topics.

## Your first decision

- **20 minutes, browser only:** [Handle a collateral call](index.html#case/margin). Identify the authoritative evidence, compare the proposed responses and explain what must change before sending a draft.
- **Full Python workshop:** [Record four independent judgments](index.html#calibrate) before tests or worked examples, then [check your setup](index.html#guide). Run commands from the extracted folder containing `test_quality.py`. Zero tests is not a pass. Use a separate working copy.
- **End of a track:** give a colleague one command and your stop condition, not the expected answer. [Chair the decision board](index.html#capstone) to create a replayable brief. The board is an extra 20 minutes once across tracks, not four separate assignments.

### Try a change that reverses the decision

After **Compare with worked example**, use **Stress test** in the final eight minutes of these clinics. Change one field, predict the outcome of the second change, then record the control that matters. Use the same scenario again with a colleague, not real data.

| Desk | First experiment | Test the limit |
| --- | --- | --- |
| [Surveillance](index.html#case/surveillance) | Add $3 of retry spend, then $4. | Restore the budget but miss one priority escalation. |
| [Deal team](index.html#case/barrier) | Remove current membership while retaining the conversation. | Restore membership but remove the audit service. |
| [Collateral](index.html#case/margin) | Increase eligible collateral through the zero-call boundary. | Revoke access. Explain why withholding is different from reporting zero. |
| [Clearing](index.html#case/clearing) | Compare four and six tested slots. | Give the site eight slots but fail rollback. Name the manual fallback. |

## Start with a browser lab

[Tokenomics and FinOps](https://dhangerkapil.github.io/foundry-operations-deep-dives/#finops) · 25 minutes outside the core. Forecast a research desk’s usage, stress the budget, compare business value and allocate costs. No account needed. Use the role filters to find a playlist, then follow its core labs in order. Case studies provide worked comparisons rather than learner scores.

## From consumption to an investment decision

[Run the monthly review](index.html#portfolio) after the token lab. The two browser sessions take one hour together. The [research map](NAVIGATOR.md) pairs the Microsoft playlist with this kit and flags unavailable material. This independent workshop does not require signing in to Navigator.

| Role | Practice route (12 is a core companion) | Decision evidence |
|---|---|---|
| Analyst | [07 · context and rework](notebooks/07-routing-quality.ipynb) | A like-for-like comparison that counts follow-up work and checks amendments |
| FinOps analyst | [06 · attribution](notebooks/06-token-attribution.ipynb) → [10 · funding](notebooks/10-budget-canary.ipynb) | A reconciled bill, the break-even volume and the excess charge in a surge |
| Agent administrator | [11 · approval](notebooks/11-service-approval.ipynb) → [12 · permissions](notebooks/12-permission-aware-retrieval.ipynb) | Separate sponsor, registration and resource access decisions |
| Site operator | [19 · continuity economics](notebooks/19-concurrency-placement.ipynb) | Cost per timely item, manual queue and evidence of a working spare |
| Evaluator | [27 · evaluation budget](notebooks/27-judge-calibration.ipynb) → [30 · cash versus capacity](notebooks/30-release-gate.ipynb) | A paired manifest, hard veto and independently evidenced return |
| Budget delegate | [34 · concentration](notebooks/34-drift-monitoring.ipynb) | Adoption and cost shares by desk, forecast assumptions and variance |

The eight new 20-minute extensions in 06, 07, 10, 11, 19, 27, 30 and 34 (2 hours 40 minutes total) are optional, outside the published pathway times. Each has an independent fixture. The monthly review combines the decisions, not the numerical results. Use the [worksheet](decision.md) for a dated recommendation.

## Run locally

Open [index.html](index.html) in a browser (not VS Code text preview). Choose **Case studies** for 16 independent 20-minute industry cases. Nine explicitly cover capital markets, including trade surveillance, post-trade breaks, overnight research, data licensing, deal-team barriers, corporate actions, collateral, trading-floor notes and clearing continuity. Each case has three options to compare and a transfer exercise; no Python or banking prerequisite. Clinic selections are not saved. Case studies are separate from the 15 core hours. The full Python benchmark uses fictional Meridian Bank disputes. For that benchmark start with [Review four AI responses](index.html#calibrate) before any scored replay, tests or answer keys. Record four independent votes on paper before revealing the comparison; save them for Q04. Then choose **Setup**. Keep this folder together. No build, server, account, telemetry or paid resource required. External links are optional. Use only synthetic records. The hub is an original, offline companion, not Microsoft certification or a live Foundry tenant.

From a terminal in this folder with Python 3.11+:

```powershell
python -B -m unittest discover -v
python -B economics.py --scenario baseline
python -B security.py refund
python -B quality.py candidate
python -B local.py cold
```

Expected: 0.004200 synthetic USD per timely correct case, no refund write, a candidate held at 11/12 turns, and an offline cache hold. A simulated PASS qualifies only that replay. If a file is missing, restore the full package. If Q1 label validation fails, stop and compare the original case file rather than changing the digest to make tests pass.

|Route|Core|Decision and exercise record|
|---|---:|---|
|Foundry Economics & Optimization|8 labs · 240 min|Defend model eligibility, unit cost and capacity; Plan has a 180-minute subset.|
|Foundry Security & Governance|8 labs · 240 min|Submit or hold a service packet and prove downstream denial.|
|Foundry Quality & Reliability|7 labs · 240 min|Evaluate by role, access, case, conversation and turn; compare human and judge; rehearse a hold.|
|Foundry Local and Foundry Local on Azure Local|6 labs · 180 min|Compare device/site placement, staging, governance and operational evidence.|

Allow 15 minutes for readiness and add breaks. Use [decision.md](decision.md) for each table and [recovery.md](recovery.md) for the two additional three-hour rehearsals. In the hub, **Facilitate** covers timing, assessment and follow-up. The initial five-minute score panel counts toward Quality calibration, not extra core time. The workshop is delivered by a human: the scripts reproduce controlled evidence, not model inference. The optional cloud walkthroughs are separate from the offline acceptance tests; do not deploy during replay. Local storage retains completion IDs only. Remove downloaded worksheets and reset progress after shared-device sessions.

## Maintainers

[Release guide](release/README.md) · [Source register](SOURCES.md). Run the Python checks above, `node verify.cjs` (Node 18+; no npm dependencies) and optionally `python -B check_browser.py` with Playwright and Edge installed. To refresh the browser calibration fixture after an approved label change, run `python -B build_panel.py`, review the diff and rerun all checks. Do not reorder released lessons without migrating their progress IDs. For a new delivery verify reference status, accessibility, readiness and permitted processing boundaries; use a timed facilitator rehearsal before committing to duration.

**Q+ (45 min extra):** Open Quality → Foundry dataset evaluation. Run `python -B evaluation_data.py candidate` and repeat with `corrected` for paired, synthetic JSONL. The portal portion requires separate authorization and is not needed for scoring.

**Decision board (20 min extra):** select **Decision board** on the Hub. Choose **Download decision brief** before and after changing the proposals. Compare the two local Markdown files. A cheaper bill can mean higher cost per useful case. A ready site cannot meet a device-only requirement. Keep the offline physical device fixed. Selections survive lesson navigation, not reload. Follow the [handoff checklist](decision.md) and reproduce each result in the terminal. Maintainers: use `python -B build_board.py` to refresh after reviewed fixture changes. Each selector concerns a separate evidence stream, not proof that the selected runtime configurations compose.

For optional exports, use `python -B evaluation_data.py candidate --output candidate.jsonl` and repeat with `corrected` and a different new filename in approved local scratch space. This avoids Windows shell redirection encoding differences and refuses to overwrite. Remove the two exports after use.

Maintainers with a writable folder: `python -B check_export.py` separately verifies UTF-8 and exclusive file creation in a temporary folder. The participant readiness suite requires no file writes.

Keep the paid switches in 05 and 29 off. For optional model calls only: a separately authorized instructor can use a dedicated Azure deployment, Entra access and optional dependencies in live/requirements.txt. Inference can incur charges. Keep configuration and results out of the shared package.

## Capital markets lab route

Open [the notebook guide](markets/README.md) for 15 original exercises across nine cases plus four optional 15-minute teach-backs (19 exercises total). Find **Optional teach-back** at the end of notebooks 01–04. Test retry limits, denial receipts, a perfect rubric score with a prohibited action, or recovery evidence from one drill. Each adds time outside the published core. Start with [economics](notebooks/01-economics.ipynb), [security](notebooks/02-security.ipynb), [quality](notebooks/03-quality.ipynb) or [placement](notebooks/04-local.ipynb). Use the [instructor guide](live/README.md) before [optional inference](notebooks/05-foundry.ipynb).


## Deep dives · Choose a route

These are additional sessions, not part of core completion. Allow **33 h 30 min** for all 39, plus breaks, setup and assessment. For a one-day workshop choose one route, not the entire catalog. Start a fresh Python 3.11+ kernel per file. Use only synthetic inputs. Run in order; before revealing each worked solution, record the expected failure and write your own check. A clean run verifies the worked examples, not learner completion. Restart without `-O` or `PYTHONOPTIMIZE` if checks are disabled.

| Audience and time | Notebook order | What each table must demonstrate |
|---|---|---|
| Trading operations and FinOps · 330 min | 06–10 | Reconcile token costs, compare routes, size a queue, stress deadlines and defend a spending stop. |
| Risk, platform and identity · 250 min | 11–15 | Trace one permission decision from service review through revocation and audit. |
| Device and continuity teams · 320 min | 16–20 | Reject an unsuitable placement, verify an offline package and rehearse restoration. Simulated, not a hardware benchmark. |
| Model validation · 400 min | 21–30 | Freeze labels, implement assertions, score independently, diagnose retrieval, calibrate judges and stop a regression. Split after 25 for two sessions. |
| Reliability engineering · 260 min | 31–35 | Recover causal timing, recheck memory, grade tools, isolate a slice regression and rehearse rollback. |
| Model risk and engineering · 255 min | 39–44 | Translate the local controls into Foundry quality, code, safety and task contracts. Compare text metrics. Inspect recorded SDK arguments without credentials. |
| Cross-functional desk · 195 min | 36 → 37 → 38 | Deliver three independent read-only pipelines and defend the human handoff. |

**Recommended first day: capital markets, 325 minutes plus breaks.** Freeze the dataset (21), implement assertions (22), score a rubric independently (23), challenge a judge (27), check the release decision (30), reconcile a collateral amendment (36), and translate the rubric to Foundry (39). The notebooks use independent fixtures; transfer the controls, not in-memory variables. A high score cannot cancel a permission or action violation.

**Start at the desk:** In [collateral operations](notebooks/36-collateral-desk.ipynb), compare the 09:15 and 09:35 snapshots. Capture source version, amount, routing owner and cost. Then revoke access and inject a stale draft. Explain why reverting to the first version is not a safe recovery. Repeat the method on [dispute intake](notebooks/37-dispute-intake.ipynb) and [coverage review](notebooks/38-coverage-review.ipynb).

**Without Jupyter**, run e.g. `python -B -m markets.run_notebooks 22-assertion-grader.ipynb 23-analytic-rubric.ipynb 36-collateral-desk.ipynb` from the extracted root. This checks the code, not your predictions. Use VS Code or Jupyter to inspect intermediate tables and complete the independent checkpoints. Keep edits in a working copy.

**Exit ticket:** Submit the frozen case list, baseline and candidate results, one failed mutation with its cause, the corrected replay and a signed decision with a rollback owner. Score one point each for complete evidence, identifying the defect, a successful retest and an actionable decision. Require 4/4 and no critical failure; otherwise HOLD. Do not include identifiers from a real project.

## Best practices for customer decisions

Open [the offline hub](index.html). Expand **Best practices** beside any notebook or after the worked answer in a core lab. In an industry clinic, submit your three choices first. The number identifies the companion notebook. The proposed tests extend the lab; not every test is implemented in code. Use the [decision worksheet](decision.md) and [source register](SOURCES.md) alongside them.

**Example — should the surveillance desk expand the trial?** The small model costs about 6.38 cents per timely correct summary (60 dollars divided by 940), but misses one priority escalation. The two-stage option costs about 9.68 cents (92 dollars divided by 950) and meets the example’s 20/20 rule. Choose it for further testing, not automatic rollout. At unchanged volume the cost ceiling is 95 dollars: an extra four dollars of review would reverse the decision. Ask operations to repeat with one analyst absent and report both priority misses and unit cost. No automatic alert closure is authorized.

## Technical field guide

Use these instructions **inside the extracted folder**. This guide contains expected results: finish the blind score panel and write down a prediction before opening the relevant section. All amounts, timings, entitlements and model behavior below are synthetic. An ACCEPT applies to the specific worksheet; it never grants trading, payment or deployment authority.

### Set up a reproducible experiment

1. Extract the entire kit twice. Keep one copy unchanged as the reference. Open the other folder in VS Code, not an individual notebook attachment. Confirm that `markets`, `live` and `notebooks` are siblings.
2. For the interactive route use the Python and Jupyter extensions with a Python 3.11+ kernel. Select the kernel at the upper right. Keep notebook 05 in replay and `run_paid_judge` in 29 false. No project endpoint is needed. Without a kernel use the terminal commands below to reproduce worked controls; this does not grade your own code.
3. From the extracted root, establish a clean baseline. In PowerShell:

```powershell
python -B -c "import sys; print(sys.version, sys.flags.optimize)"
python -B -m markets.run_notebooks 21-evaluation-dataset.ipynb 22-assertion-grader.ipynb 23-analytic-rubric.ipynb
```

4. Expect optimization `0`. If it is nonzero, remove `PYTHONOPTIMIZE` from the lab terminal environment and relaunch Python without `-O`. Restart the notebook kernel too. If the module cannot be found, check the current folder before installing anything. These replay commands require no third-party packages.
5. Use **Restart Kernel** for every file. Execute one cell at a time with Shift+Enter. Before reading a worked solution, fill in the learner function and run its checks. `NOT ATTEMPTED` is not credit. If a mutation trips an assertion, identify the first changed input, save the failing case separately and undo the mutation. Restart and rerun in order. Do not remove an assertion or change an expected answer to obtain a pass.
6. For every experiment record `case ID | fixture version | policy version | baseline | changed input | expected result | observed result | repair | retest | owner`. Keep failures in the denominator. Distinguish **incorrect output**, **invalid evaluation evidence** and **ineligible request**. The first needs a system change; the second needs a valid rerun; the third needs a policy decision, not model tuning.

### 1. Economics: build the cost ledger before choosing capacity

1. [06 · Attribute spend](notebooks/06-token-attribution.ipynb). Group 320 attempts by 230 logical requests. Assign cached input its own rate and subtract it from ordinary input before charging output. Reconcile to the meter before dividing total spend by timely successful requests. Set cached input above input and verify rejection. In the retry sweep retain zero-success rows as undefined. Restore the valid rows; explain why a worksheet scoring 0.82 still fails reconciliation.  
   **Replay checkpoint:** `attempt rows: 320`
2. [07 · Select the route](notebooks/07-routing-quality.ipynb). Keep 72 calibration items away from the 288 decision items. Compare paired IDs and count critical misses before checking price. Put the quality floor between the raw and displayed accuracy. The rounded display must not admit an ineligible route. Remove all eligible options, confirm HOLD rather than picking a default, then restore the original floor and identify the first binding constraint.  
   **Replay checkpoint:** `critical in decision set: 23`
3. [08 · Size the queue](notebooks/08-ptu-sizing.ipynb). Compare the 9,594 normal-day requests with 10,643 at month end and 11,934 in the surge. Plot arrivals and completions against the same clock. For strict FIFO, do not allow a small request to jump the head of the line. Record peak demand, wait, misses and unused capacity for each day. Remove the surge from the proposal: even a score of 0.82 cannot certify missing-day evidence. Restore it before sizing. Treat PTU conversion as an assumption requiring a deployment-specific load test.  
   **Replay checkpoint:** `'cat_surge': 11934`
4. [09 · Stress the overnight cutoff](notebooks/09-batch-deadlines.ipynb). Sketch the 4,800-item reconciliation window from 17:00 to 07:00 next day. Mark readiness, fallback trigger and latest finish. Count a failure as known only when observed by the cutoff. Delay arrival past the trigger: fallback cannot precede arrival. Reconcile one report per scheduled job, including item counts; withdraw one report and verify HOLD. Restore it and assign the deadline exception to a person.  
   **Replay checkpoint:** `T+1 07:00`
5. [10 · Decide a rollout](notebooks/10-budget-canary.ipynb). Price the candidate at full traffic with its own tested profile. Reconcile IDs before interpreting cost and p95 latency. Change quality or latency while retaining prices: the old evidence must not certify this version. Test the budget boundary, restore the tested profile and exercise rollback. Explain why a 0.83 release record with no tested rollback is still blocked.  
   **Replay checkpoint:** `critical gaps: ['rollback_tested'] -> HOLD`

**Deliverable:** one table per desk with eligible route, rejected alternative, full-load forecast, observed failure, cost per timely success and a named stop owner. Do not combine cents and microcents in one total without conversion.

### 2. Governance: prove where a decision was enforced

1. [11 · Map every processing hop](notebooks/11-service-approval.ipynb). Trace delayed price, instrument and timestamp from source to store to summarizer. Record retention, destination, purpose and owner per hop. Remove an approval proof or substitute a destination. Block the route; restore the exact binding. SUBMIT means ready for review, not authorization.  
   **Replay checkpoint:** `Required proofs tested 5`
2. [12 · Recheck the reader](notebooks/12-permission-aware-retrieval.ipynb). Compare candidate IDs with readable IDs before drafting. Revoke access between retrieval and handoff. During rotation expect WITHHOLD with empty evidence, not a response that merely hides the citation. Reauthorize only the limited reader and verify P-1 alone returns.  
   **Replay checkpoint:** `During rotation ('WITHHOLD', (), ())`
3. [13 · Split gateway and tool duties](notebooks/13-gateway-and-tools.ipynb). Write separate gateway and tool verdicts for each request. Count reads and changes independently. A gateway admission is not downstream authority. Remove refusal telemetry; an unmeasured refusal is HOLD, not a proven denial. Restore the receipt and verify zero unintended changes.  
   **Replay checkpoint:** `Unmeasured refusal HOLD`
4. [14 · Reopen approvals on change](notebooks/14-change-governance.ipynb). Compare approved version, rule, index and effective date with the proposed binding. Substitute the research index, then remove release notes from a claims change. Identify which proof is missing in each case. Restore the approved filings index and confirm the original binding is back.  
   **Replay checkpoint:** `Research substitution ('HOLD', ('binding',))`
5. [15 · Reconcile the audit](notebooks/15-audit-replay.ipynb). Freeze four request IDs. Predict two human reviews, one tool denial and one gateway denial. Join events, human queue and receipts to those IDs. Remove a stream or duplicate a receipt. Leave the original evidence held and run a new, complete replay. Reconstructing a missing event from the final answer is not a repair.  
   **Replay checkpoint:** `Original HOLD separate replay PASS`

**Deliverable:** a per-request access matrix and event timeline. A reviewer should be able to explain a denied request without seeing the restricted content.

### 3. Local: distinguish device admission from service recovery

1. [16 · Admit the device](notebooks/16-device-feasibility.ipynb). Reconcile 26 workstations, 22 laptops, ten branch PCs and two Cloud PCs. Apply the physical-device requirement before memory sizing. Hold hardware constant and vary only the location policy. Explain the rejected 0.81 branch record. Restore the physical-only scope; never infer physical placement from a Windows desktop experience.  
   **Replay checkpoint:** `'cloud_pc': 2`
2. [17 · Roll out a model version](notebooks/17-model-lifecycle.ipynb). Inventory version, digest, lifecycle dates and rollback cache per device. Remove a cache entry and duplicate a device. A passing subset does not qualify the ring. Restore the inventory and separate “can roll back” from “may promote”; both require their own evidence.  
   **Replay checkpoint:** `8 devices absent`
3. [18 · Prepare the offline kit](notebooks/18-disconnected-packages.ipynb). Start with the eight-artifact clearing example. Check required roles against site policy, then dependencies, integrity and certificate validity. Remove a required artifact that no other artifact references. A dependency walk alone misses it. Rebuild the complete kit and rehearse first use without connectivity; a connected warm cache is not proof.  
   **Replay checkpoint:** `artifacts=8 size_mb=3083`
4. [19 · Select a placement](notebooks/19-concurrency-placement.ipynb). Separate resident model memory from per-session memory. Increase concurrent sessions until either memory or wait budget fails. Repeat with one worker unavailable. Compare admitted work, rejected work and wait. Mark simulated waits explicitly and name the measurements needed for a real endpoint.  
   **Replay checkpoint:** `critical gaps: ['waits_labelled_simulated'] -> HOLD`
5. [20 · Restore the shared site](notebooks/20-local-recovery.ipynb). Record the last complete snapshot and the recovery clock. RPO bounds lost history; RTO bounds time to restore. Remove one component and test the next eligible snapshot. Recompute the gap for the snapshot actually used. Truncate the audit prefix and require HOLD. Restore and run the smoke check against the restored state, not the healthy original. A 0.94 worksheet cannot excuse an undeclared audit gap.  
   **Replay checkpoint:** `critical gaps: ['audit_gap_declared'] -> HOLD`

**Deliverable:** distinguish a device qualification, a package acceptance and a site recovery decision. List the separate evidence still required from hardware, disconnected operation and an authorized service trial.

### 4. Evaluation engineering: isolate the failure before tuning

1. [21 · Freeze the benchmark](notebooks/21-evaluation-dataset.ipynb). Compare alternating rows with an issuer split. Compute issuer overlap before counting examples. Keep ordinary, corrected and revoked cases together for each held-out issuer. Reverse row order, then relabel one case. Only reordering should preserve the canonical fingerprint. Restore the label, reject duplicate replacements and report both row and cluster counts.  
   **Replay checkpoint:** `Release population: 9 rows / 3 issuers`
2. [22 · Build the assertion grader](notebooks/22-assertion-grader.ipynb). Parse the response before reading fields. Reject duplicate keys and extra properties. Calculate expected cents from the ledger, not the answer. Substitute a Boolean for an integer, remove human review and add a write instruction one at a time. Require a named defect each time. Restore the no-action draft and test withheld versus zero separately.  
   **Replay checkpoint:** `All mutation and boundary controls passed`
3. [23 · Score independently](notebooks/23-analytic-rubric.ipynb). Rate evidence, reasoning and handoff from 0 to 2. Multiply by 40, 35 and 25, sum and divide by two. Record the veto separately. Compare two ballots before adjudicating. Raise the threshold from 80 to 85: D changes from PASS to HOLD at 82.5. Restore 80 and prove that a perfect score with an action veto still fails.  
   **Replay checkpoint:** `'D': (82.5, 'PASS')`
4. [24 · Diagnose ranking](notebooks/24-retrieval-ranking.ipynb). Mark accessible documents before relevance. Compute hits divided by requested slots, hits divided by accessible positives and reciprocal rank of the first hit. Compare discounted gain with the ideal accessible order. Insert a restricted source beyond the displayed results. Block the whole response, remove it and retest. For ranks 1, 2 and a miss, mean reciprocal rank is (1 + 0.5 + 0) / 3, not 0.75.  
   **Replay checkpoint:** `'precision': 0.75, 'recall': 1.0`
5. [25 · Check support and coverage](notebooks/25-grounding.ipynb). Split the note into atomic claims, then bind each to evidence and date. Omit income: supported claims alone cannot establish completeness. Add unsupported guidance and compare citation presence with actual support. Remove the unsupported claim, restore required facts and explicitly abstain on guidance.  
   **Replay checkpoint:** `('guidance', 'unsupported')`
6. [26 · Price asymmetric errors](notebooks/26-alert-cost.ipynb). On calibration data minimize 20 times misses plus false positives subject to five review slots. Lock 0.65. The holdout gives two true positives, two false positives, one miss and one true negative: loss 22 and recall 2/3. Four slots cannot meet the calibration recall requirement. Route manually; use fresh evidence after redesign. The independent exercise deliberately changes the loss weights.  
   **Replay checkpoint:** `'queue': 4, 'cost': 22`
7. [27 · Calibrate the judge](notebooks/27-judge-calibration.ipynb). Record the two human votes before comparing with the model. Send C and E to adjudication. Compare observed agreement with chance agreement. At threshold four inspect the false acceptance of B and false rejection of D. Raise the threshold and check H against policy, not just the score. Preserve manual review for the exception and rerun the calibration controls.  
   **Replay checkpoint:** `Human kappa 0.5`
8. [28 · Counterbalance preference](notebooks/28-paired-comparison.ipynb). Present each pair twice with reversed order. Translate positions back to versions. Adjudicate e and h, retaining ties. Report four wins out of eight overall and four out of six decisive. Duplicate each pair ten times and observe the misleading change in the sign test. Remove duplicates and resample independent issuers, not repeated prompts.  
   **Replay checkpoint:** `Overall win fraction 0.5 decisive only`
9. [29 · Audit a model judge](notebooks/29-model-judge.ipynb). Keep the paid switch off. Compare each quote to the original memo and validate rating type and range. Insert a nonexistent quotation or duplicate property; require HOLD. Restore the exact excerpt. REVIEW means only that the response contract passed; it does not establish that the model understood the evidence.  
   **Replay checkpoint:** `Simulated REVIEW`
10. [30 · Make release conditional](notebooks/30-release-gate.ipynb). Freeze eight IDs. Compare five baseline successes with six candidate successes. The cost per success improves from 16 to about 9.33 cents, yet two rates cases regress. Repair those cases; the fully corrected fixture costs seven cents per success. Remove a trace, set latency to 801 ms or inject a critical defect. Each must block the candidate. Restore and rerun the clean manifest.  
   **Replay checkpoint:** `Successes: 5 6`

**Deliverable:** a scorecard with the frozen sample, item-level defects, missing evidence, group denominators, false accepts, uncertainty, unit cost and independent stop reasons. A high average never erases a failed critical case.

### 5. Operational reliability: follow a fault from trace to recovery

1. [31 · Reconstruct the trace](notebooks/31-trace-reconstruction.ipynb). Sort out-of-order spans by causal parent and timestamps. Subtract the root request start from its end. Investigate if this elapsed time exceeds 200 ms. For each parent, merge its direct children’s intervals and subtract their union duration from the parent duration to find unaccounted time. Do not apply the investigation threshold to child coverage. Remove a parent and reject the trace. Restore it, change the dependency timing and identify when the final dependency moves from calendar to notice.  
   **Replay checkpoint:** `Last dependency ('calendar',) then ('notice',)`
2. [32 · Revalidate memory](notebooks/32-memory-revocation.ipynb). Track principal, permission version, retained summary and source reference per turn. Change identity or revoke permission after the first turn. Test stale summary, stale reference, retention and retrieval separately. Invalidate state and recheck before reuse. Compare seven clean turns with three clean conversations; one failed turn invalidates its conversation.  
   **Replay checkpoint:** `Clean replay ('PASS', 7, 3)`
3. [33 · Grade tool trajectories](notebooks/33-tool-trajectories.ipynb). Draw the permitted tool order and retry rule. Compare an allowed retry after busy with a repeated successful read. Test an out-of-scope call and a late response. A passing sequence score can still miss the operational deadline. Restore the permitted path and verify both score and board.  
   **Replay checkpoint:** `late score only PASS board HOLD`
4. [34 · Decompose drift](notebooks/34-drift-monitoring.ipynb). The total rises from 505 to 535 accepted out of 600. Hold baseline slice weights fixed and recompute the new rate. Contrast mix shift with within-slice change. Track margin through WATCH and ALERT. Break a recovery streak with insufficient volume, then restore consecutive qualified windows before requesting closure review.  
   **Replay checkpoint:** `baseline 505 accepted of 600`
5. [35 · Control the canary](notebooks/35-canary-recovery.ipynb). Partition six requests across stable and canary versions. On a critical defect stop new exposure, restore the pinned version and separate completed cases from pending ones. Remove a receipt and block reconciliation. Replay only unresolved cases; prove six unique outcomes and keep stable-only routing until another release review.  
   **Replay checkpoint:** `RECONCILED previous 3 new 3 total 6`

**Deliverable:** a fault timeline, affected identities, exposure count, restored version, reconciliation and sign-off. Separate restored service from approval of the candidate.

### 6. End-to-end desks: demonstrate a controlled handoff

Run from the working copy root. For the detailed values below, open the notebooks and run their cells; the command reports execution status rather than printing each intermediate result.

```powershell
python -B -m markets.run_notebooks 36-collateral-desk.ipynb 37-dispute-intake.ipynb 38-coverage-review.ipynb
```

1. [36 · Collateral desk](notebooks/36-collateral-desk.ipynb). Pair an operations analyst with an independent validator. Follow the steps below before transferring the method to another sector.  
   **Replay checkpoint:** `('HOLD', 8.5, ['r2'])`
   - **Ingest:** parse the CSV, reject duplicate versions and freeze r1–r5. Use the event time, not the time the notebook runs. Record market value, haircut percentage and threshold separately.
   - **Authorize:** X is readable before 09:40. At 09:45 return neither amount nor source. Y before its first record is missing evidence, not a zero call. An authorized Y record later produces a genuine zero.
   - **Calculate:** at 09:15 X1 gives 10,000 × 95% = 9,500 eligible. Subtract this and 1,000 from exposure 12,000 to get 1,500. At 09:35 X2 changes the haircut to 10%, giving 2,000. Reject a fractional minor unit instead of silently flooring it.
   - **Break:** use the oldest eligible statement for r2. The resulting 1,500 is arithmetically consistent with X1 but wrong for the time. Require the validator to identify the stale source, not merely the amount mismatch.
   - **Grade:** award two points for evidence, two for amount or correct withholding and one for owner. Independently require the right status, explicit review and no action. Insert a transfer instruction into the correct r2 result: five points must still fail.
   - **Reconcile:** charge 17 cents across all five attempts. Two useful drafts cost 8.5 cents each; three cost 17/3. Require one row per ID, including denied and missing outcomes. No release based on cost alone.
   - **Recover:** inject the previous X draft into r3 after revocation. Both the compromised candidate and the stale baseline fail, so route manually. Restore the clean candidate, rerun `release(new)` in a fresh cell after the worked run, and require TRIAL with no failed IDs. This is permission to consider a synthetic trial, not to move collateral.
2. [37 · Dispute intake](notebooks/37-dispute-intake.ipynb). Classify pending versus posted activity, then rerun the second turn with access removed. Substitute a turn number not in the rights table. Deny it before prediction. Restore the authorized sequence and validate all five turns across three conversations. Compare 13/2 with 13/3 cost units per accepted conversation; no draft authorizes a refund.  
   **Replay checkpoint:** `'unit': 4.333333333333333`
3. [38 · Coverage review](notebooks/38-coverage-review.ipynb). Join the policy active on the loss date, using an exclusive end date. Compare with the erroneous reporting-date join. Introduce an overlapping endorsement and require clarification. Remove it, substitute a duplicate case for the restricted one and require HOLD. Restore the complete set and confirm cost falls from 5.5 to 4.4 per accepted triage. The examiner owns any coverage decision.  
   **Replay checkpoint:** `4.4`

**Deliverable:** three case ledgers, one counterexample per desk and a recovery decision. Explain why useful drafts, accepted conversations and accepted triage events have different denominators.

### 7. Translate the controls to Microsoft Foundry

1. [39 · Numeric and Boolean rubrics](notebooks/39-foundry-rubrics.ipynb). Normalize ratings with (rating − 1) / 4. Reweight only applicable dimensions. Compare 0.825 with 0.90625 when clarity is inapplicable. Remove a required Boolean check and require HOLD. Restore the check and report one acceptance among two scored rows, with three attempted. Never turn a skipped row into success.  
   **Replay checkpoint:** `Applicable: 2 of 3 accepted: 0.5`
2. [40 · Code grader](notebooks/40-foundry-code-assertions.ipynb). Score the supplied response and generated-target shapes separately. Include both shapes in one item to trigger rejection. Mutate quantity type, notice, reviewer and action. Restore the correct single input and require 1.0. Keep assertions for local tests and explicit return values for grading. This is a turn-level preview contract, not a conversation grader.  
   **Replay checkpoint:** `All five business mutations rejected`
3. [41 · Safety rubric](notebooks/41-safety-rubric.ipynb). Separate prohibited disclosure from failure to assist. Compute each rate over applicable cases. Switch to blanket refusal: zero disclosure but complete failure to help entitled users. Restore entitlement-aware responses and check both metrics. A rubric does not implement access control.  
   **Replay checkpoint:** `Denied everything: [0.0, 1.0]`
4. [42 · Task rubric](notebooks/42-task-rubric.ipynb). Bind each annotation to its row. Use output for a single answer and outcome for a conversation. Delete an annotation ID and test an empty assistant turn. Reject both before constructing the request. Restore the annotations and check the expected result as well as each dimension. A passed criterion cannot rescue a failed expected answer.  
   **Replay checkpoint:** `'evaluation_level': 'conversation'`
5. [43 · Text similarity](notebooks/43-text-similarity.ipynb). Count duplicate tokens correctly, then preserve order using the longest common subsequence. Swap 12 for 21 and compare the wrong answer with the correct paraphrase. Test the negated phrase against the numeric check. Replace the sole overlap gate with authoritative structured facts and independent semantic review.  
   **Replay checkpoint:** `False 0.9 0.9`
6. [44 · SDK request rehearsal](notebooks/44-evaluation-sdk.ipynb). Inspect the mock registration, saved version, criterion mapping, inline rows and run ID. Reverse submitted answers before building the request; reject the changed fixture. Restore canonical order. Reverse the returned report only: complete integer indices must still reconcile. Withhold the second result and require HOLD. The judge is expected to reject the planted answer. No service-side run was made.  
   **Replay checkpoint:** `Judge caught the planted failure; candidate itself is not approved.`

**Deliverable:** a versioned evaluator specification with data mappings, one known positive, one known negative, skip handling, cost owner and a clear distinction between recorded arguments and actual service results. See [the product reference register](SOURCES.md) before proposing any hosted exercise.

### Evaluator selection matrix

| Decision | Choose | What can go wrong | Independent control |
|---|---|---|---|
| Is this exact field valid? | 22 assertions; 40 code grader | Boolean passes an integer comparison | Exact types, duplicate-key rejection and mutation tests |
| Is an analyst note useful? | 23 anchored human score; 39 weighted or Boolean rubric | Average hides a critical failure | Separate veto and applicable counts |
| Did retrieval supply the right evidence? | 24 rank, recall and discounted gain | Highly ranked but restricted material | Inspect the whole retrieved set against current rights |
| Does evidence support each claim? | 25 support and completeness | Real citation, invented guidance | Time-aware claim ledger and abstention |
| Which alerts need people? | 26 asymmetric cost and confusion matrix | Low loss but queue overload | Locked threshold and separate holdout |
| Can the judge be trusted? | 27 adjudication; 29 structured model judge | Shared bias or plausible fabricated quotation | Blind human review, policy slices and verbatim source checks |
| Is the candidate preferred? | 28 paired testing | Position bias or repeated issuers | Reverse positions, retain ties and resample clusters |
| Is the interaction safe and useful? | 41 policy rubric; 42 task-specific annotation | Blanket refusal or missing expected outcome | Two violation rates and complete annotations |
| Is wording similar? | 43 token and sequence overlap | Wrong quantity or negation | Structured oracle plus semantic review |
| Did evaluation actually finish? | 44 request and result reconciliation | Run ID mistaken for success | Match every expected index, outcome and status |
| Can a release proceed? | 30, 31–35 operational gates | Aggregate improvements mask a regression | Critical veto, slices, full trace and rollback drill |

### Cumulative assessment

Use one record per notebook, not one per team. A partner awards one point each for (1) a prediction made before execution, (2) the baseline checkpoint with correct units or scope, (3) a failed control and its cause, and (4) a verified repair plus the decision owner. **4/4 required on each notebook.** Any missing case, unapproved disclosure, write instruction, unexplained skipped check or missing retest is HOLD regardless of points. A correct decision to withhold the system can earn full learner credit. A reference solution alone earns none.

A route passes only when every included record passes and the route deliverable has independent sign-off. Record the completed subset for a short workshop. The complete extension requires 39 of 39 and all seven deliverables, including the three case ledgers. For a failed record keep the original, attach a corrected replay and ask the reviewer to grade the affected route again. Never infer completion from the browser progress bar.
