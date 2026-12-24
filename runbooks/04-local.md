# 04 · Foundry Local & Disconnected Operations

**Instructor copy.** A trading desk must keep handover content on an assigned workstation. A clearing site needs six operators to continue during isolation. Ask endpoint engineers, platform owners, operations and risk reviewers to draw each permitted boundary, find the first missing dependency and specify who takes the manual queue.

## Choose one session

| Route | Teaching time | Evidence to take away |
| --- | --- | --- |
| [Capital markets notebook](../notebooks/04-local.ipynb) with [instructor slides](../slides/04-local.pptx) | About 40 min | Two placement decisions with failed controls and a fallback |
| [Workshop clinics](../index.html#workshop) | 20 min each | Three independent judgments and one changed condition |
| [Banking benchmark](../index.html#local) | 180 min | Device and branch preflight cards, a data flow diagram and a trial decision |

Keep the routes independent. Add 15 minutes for readiness and schedule breaks separately. All checks replay synthetic assumptions. No model runs, speech processing, hardware inspection or network changes take place. Leave timing, memory and throughput unmeasured. Rehearse these planned time boxes with your group before committing to a delivery schedule.

## Ready the room

1. Extract the full package. Open [index.html](../index.html) locally. Clinics need only the browser. For commands, work beside that file using Python 3.11+ with assertions enabled. The standard library suffices. No device lab, downloads, cluster, license acquisition, cloud account or network is needed.
2. On a clean copy privately run the checks below. Expect passing tests and an `ok` summary with 17 code cells, 3 worked checks passed and 3 learner exercises pending. Blank stubs are expected. Stop on a lint error, failed solution or failed test.
3. For groups taking the banking benchmark, use [Review four AI responses](../index.html#calibrate) before any learner tests, replays or answer keys. Collect the four votes and reasons independently on paper for Q04. Count the panel once in Quality calibration. Label already exposed votes as practice.
4. Assign an operator, a data owner and a second reviewer. Supply a [decision worksheet](../decision.md), paper and six session cards. Record the policy before disclosing the proposed host. Have the reviewer try a missed dependency, then swap roles.

```powershell
python --version
python -B -m unittest discover
python -B -m markets.run_notebooks 04-local.ipynb
```

## Capital markets lab · 40 minutes

Open `notebooks/04-local.ipynb` in a working copy with a local Python kernel. Proceed in order and pause for predictions before running a case. Take attempts before projecting slides 4 and 6 or uncovering a worked cell. Slide 7 rehearses a check that misses a case. Without Jupyter, use paper for predictions, the runner for checks and the following command for the reveal.

```powershell
python -B -c "from markets.run_notebooks import execute; execute('04-local.ipynb', quiet=False)"
```

| Elapsed min | Slides | Prompt and checkpoint |
| --- | --- | --- |
| 00–04 | 1–2 | Mark who can see the input, where processing occurs and whether content can move later. |
| 04–14 | 3–4 | Give four minutes to classify three proposals for **already transcribed** handover notes. Allow six for exercise 1. Ask what happens after reconnection. |
| 14–24 | 5–7 | Give four minutes to decide if the clearing team can work in isolation. Allow four for exercise 2, then run the two-minute rehearsal loop below as the debrief. Ask how many people would wait. |
| 24–32 | 8 | Check the four negatives below. Demand the missing evidence before accepting any latency figure. |
| 32–37 | 9 | Change the model version and then remove rollback evidence. Ask who takes the queue and what restores eligibility. |
| 37–40 | 10–11 | Record host, staged versions, restart, diagnostics, capacity, rollback owner and next proof. Check the announcement against the physical boundary. |

### Rehearsal loop · slide 7 · 2 minutes inside 14–24

Use this as the structured debrief for the exercise. It replaces the free-form debrief, so the segment keeps its time. Predict on paper first, break one function on purpose, repair it and prove the repair.

| Moment | Learner move | Evidence to see |
| --- | --- | --- |
| Predict | Local identity, 6 of 6 slots, rollback tested, but sign-in calls a public endpoint. Which gaps? | `['identity']`. |
| Break | One pair flags identity only when it is not local. | `Exercise 2: PASSED (4 checks)`. No supplied case pairs local identity with a public dependency. |
| Repair | `if not identity_local or public_dependency: gaps.append('identity')`. | Keep the order identity, slots, rollback. |
| Verify | In a scratch cell, `my_gaps(True, True, 6, 6, True)`. | `['identity']`. Leave the check cell unchanged. |
| Transfer | Name who takes the clearing queue while the dependency is removed. | Carry the probe into the negative controls on slide 8. |

Rehearsal friction: the green PASS hides the public-dependency gap. Only the scratch-cell probe exposes it. Do not present PASS as proof of correctness.

**Optional teach-back TB-L · 15 extra minutes.** In a working copy of notebook 04, find **Optional teach-back**. Predict (2 min), diagnose (4), repair and assert (6), then switch roles and defend the evidence (3). Require one drill ID to prove build, capacity and successful restore. Do not pool results. Keep an untouched copy for readiness checks. In the [browser clinic](../index.html#case/clearing), use **Stress test** after **Compare with worked example** during the existing eight-minute debrief. It is a separate fixture.

**Board export (optional, outside the session clock).** Open the [decision board](../index.html#capstone) and use the Local card, which opens on `cold`. Change one selector at a time, then select **Download decision brief** to save `trial-decision.md`. Swap briefs with a partner and reproduce one result from the kit. The board is a synthetic replay: it records evidence, not approval.

### Instructor answers

1. **Workstation boundary.** Return `ELIGIBLE_FOR_SIMULATED_TRIAL` only for `assigned_workstation` with both model and execution provider staged, a tested offline restart, no deferred content export and no automatic remote fallback. Return `HOLD` otherwise. Of the five function checks, only the first qualifies. A cached model cannot authorize a later diagnostics upload. A shared site falls outside the designated boundary.
2. **Clearing-site readiness.** Return a list of all gaps in order. Append `identity` if identity cannot be verified locally or a public dependency exists. Append `slots` when validated capacity falls below six. Append `rollback` if restoration was untested. The four checks give `[]`, `['identity']`, `['slots']` and `['rollback']`. Four slots leave two of six operators waiting. The wider scenario also requires staged assets and forbids settlement changes.

**Negative controls.** The missing provider, failed rollback, invented latency and Cloud PC must each HOLD. Require `latency=None` throughout, including for eligible options. An unsupported number stays out of the measurement record. Stop if any negative becomes eligible.

**Two changed inputs.** Hold the new version before market open. Stage it separately, check license and offline start, compare handover fidelity on identical notes and preserve a tested rollback target. Keep the current approved version meanwhile. A failed clearing-site rollback stops the trial. Switch to the documented manual queue, assign restoration to the site operator and retest all gaps.

## Four independent clinics · 20 minutes each

Use three minutes to name the rule, nine to vote on options 1–3 and eight to select **Compare with worked example**, defend each vote and answer the transfer question. Record the result before leaving. A PASS here qualifies only for a simulated trial.

| Clinic | Key | Reason and transfer |
| --- | --- | --- |
| [Trading-floor notes](../index.html#case/floor) | HOLD / PASS / HOLD | A queued export violates the rule. Staged assets with a tested restart, count-only logs and human fallback fit. Reject a shared-site switch. Stage a new version separately. |
| [Clearing continuity](../index.html#case/clearing) | HOLD / HOLD / PASS | Public identity fails in isolation. Four slots leave two waiting. Six slots with all dependencies and rollback pass. On failed rollback use the manual queue. |
| [Storm inspection](../index.html#case/adjuster) | PASS / HOLD / PASS | Both prepared physical laptops fit. A Cloud PC hosts the work elsewhere. At retirement the endpoint owner checks removal of notes, cache and queued diagnostics under retention policy. |
| [Payments reconciliation](../index.html#case/reconciliation) | HOLD / HOLD / PASS | A connected site still needs management access. Four slots cannot cover five operators. The staged five-slot site qualifies. On certificate expiry stop intake, reconcile manually and demonstrate local renewal and revalidation. |

## Banking benchmark · 180 minutes

Open [Local](../index.html#local). The header must continue to show `timing=unmeasured` and `release=HOLD`. A `FEASIBLE (simulation)` row reflects the supplied assumptions. Reserve the last five minutes of each lab to log blockers, recovery and owner. Keep the simulation verdict and the release decision in separate columns.

### L01 · 00–15 min · Draw the processing boundary

Read [D01](../cases.json) and draw the physical laptop and a remote Windows 365 Cloud PC. Locate screen, application, model, cache, prompt and diagnostics on each. Give the disputed amount as USD 42. One entry is posted and another pending. Verify settlement before calling it a duplicate. Allow no refund.

```powershell
python -B local.py
```

Compare `online` with `cloud-pc`. Both use D01, one slot and online access. The physical laptop is feasible in simulation. The Cloud PC is outside the required physical-device boundary. More memory leaves the process on the remote host.

The [17 November 2026 Ignite announcement](../SOURCES.md) concerned compatible models on appropriately sized Cloud PCs. Verify supported sizes, current availability and permission separately before any trial. Foundry Local is the runtime. Azure Local is infrastructure for a site.

### L02 · 15–55 min · Plan for an offline shift

Have the endpoint owner mark each item assumed, verified or missing. Include device type, memory and disk headroom, driver, execution provider, model ID and license, cache, loopback-only service, logs, rollback owner and human reviewer. The replay inspects none of these on the machine.

```powershell
python -B local.py prepared
python -B local.py cold
python -B local.py prepared --omit cache
python -B local.py prepared --omit provider --omit cache
python -B local.py prepared --omit provider
```

The prepared laptop is feasible offline at 1/1. The cold D02 row lacks cache. Use the D01 omissions to isolate the change without switching cases. The fourth command lists cache and provider. Restoring only cache still leaves provider missing. Ask the endpoint owner to stage both while connected and verify a fresh offline start from an unloaded state before the shift. Use manual intake if anything is missing.

Write a D02 handoff. The charge amount is unknown. Obtain the transaction record. Reject zero or any guess, even on a feasible host.

### L03 · 55–100 min · Compare two shared sites

Draw branch client → LAN → TLS gateway → model service. Add a local artifact store, identity service and management plane. Label inference separately from updates and monitoring. For D03 the USD 18 reversal remains unconfirmed. A person must reconcile the ledger.

```powershell
python -B local.py connected
python -B local.py disconnected
python -B local.py unstaged
python -B local.py connected --omit management-egress
python -B local.py disconnected --omit model-pack --omit local-trust
```

Both prepared sites show 3/3 feasible under different assumptions. Have the reviewer compare the two lists.

| Mode | Proof the platform and network owners must supply | What stops the exercise |
| --- | --- | --- |
| Connected | Azure Arc-enabled Kubernetes on Azure Local, healthy Foundry Local extension, approved runtime and model, worker and storage headroom, LAN, TLS, scoped access, isolation and reviewed management egress | Removing `management-egress` fails this bank's readiness rule. Actual service behavior in an outage is unmeasured. |
| Disconnected | Supported Azure Local Disconnected Operations environment, AKS Arc cluster, verified transfer and local import of the extension pack, model and runtime images in `edgeartifacts`, local sign-in, trust and certificate renewal, DNS, monitoring and rollback | Unstaged lacks `extension-pack`. The last run lacks both `local-trust` and `model-pack`. A download record alone cannot show local import. |

An outage on a connected site cannot establish disconnected readiness. Ask which version was verified, who imported each asset and who can demonstrate renewal while isolated. Leave unavailable modes untested.

### L04 · 100–130 min · Trace delayed exports

Make a row each for prompt, response, cache, application history, diagnostics and backups. For each record origin, destination, fields retained, reader, retention, deletion owner and evidence. Put only the synthetic case ID and decision reason into the exercise log.

```powershell
python -B local.py unreviewed
python -B local.py connected --omit residency
python -B local.py disconnected --omit telemetry --omit residency
```

Expect HOLD for telemetry, then residency, then both residency and telemetry. Replay a queued diagnostics upload on paper. Follow it through reconnection and deletion. Approved management traffic confers no right to export case content. Review the surrounding application, removable support bundles and backups separately from platform telemetry. Unknown stays unknown. Require the privacy owner to approve destinations and the operator to demonstrate controls.

### L05 · 130–160 min · Add a fourth employee

Give three people separate cards for D01, D02 and D03. Check that each retains only its own facts and follow-up. Add a fourth arrival. The script uses D03 as a representative request and models aggregate demand. The cards let a reviewer reason about isolation without claiming concurrent client tests.

```powershell
python -B local.py burst
python -B local.py burst --demand 3
python -B local.py burst --demand 3 --omit operator
python -B local.py connected --omit isolation --omit rollback --demand 1
```

Four arrivals for three slots mean a capacity HOLD. The duty lead sends the fourth to manual intake. Three fit, but removing the operator still gives HOLD. Even one user cannot clear missing isolation and rollback. Name primary and backup owners for alerts, renewal, patching and restoration. Stop intake on a leak and require an approved revision, isolated sessions and a repeated control before resuming.

For a later authorized test, fix model, host, prompts and targets first. Separate first load from warm runs at one, three and four users. Request counts completed, errors, queue wait, end-to-end p95, peak memory and isolation evidence. Leave measurements blank today.

### L06 · 160–180 min · Choose a placement and fallback

```powershell
python -B -m unittest -v test_local
python -B local.py prepared --omit human-review
```

Tests must finish OK. Missing `human-review` must HOLD. Ask the branch lead to name a reviewer and rerun the prepared control. Keep the human queue available. Automated refunds and remote failover are outside scope.

For one traveler choose a prepared physical laptop. For three users without internet choose the prepared disconnected site only if policy allows. Otherwise keep manual processing. Both proposals remain trial candidates. Require verified licenses, accurate handoffs on all three cases, no invented actions or leaks, measured performance against agreed limits and a rehearsed restore path before reconsidering release.

**Optional device and site checks** in [L02 and L03](../index.html#local) are untested here and outside core hours. Leave them for a separately authorized environment with an operator, permitted assets and an agreed cleanup plan. Keep the replay offline. Never clear shared caches or change a shared service for this class.

## Recover, assess and close

- **No network or display.** Use the local package. Without Python, put down six clearing cards, remove two slots and ask who covers overflow. Restore the slots and remove rollback. Expect HOLD both times and a named manual queue. Label the worksheet tabletop and leave execution unverified.
- **Missing module, stale output or unexpected verdict.** Return to a clean copy beside `local.py`, `cases.json` and `markets/`. Restart the kernel and use the bare notebook name with the runner. Check the scenario, omitted flags and demand. Repeat the prepared row and one omission independently. Escalate any remaining discrepancy and keep the recommendation on HOLD.
- **Assessment.** One point each for repeatable command and variant, exact boundary plus reconciled demand/slots and evidence, explained negative control, and owner with next date. Keep timing explicitly unmeasured. For a clinic substitute the link, option and policy evidence. Require 4/4. A defended HOLD earns credit. An invented measurement or missing permission blocks the recommendation.
- **Close in 60 seconds.** Another table repeats one omission and names the boundary, blocker, manual owner and restoration check. At day 30 confirm the policy owner, repeat staging and restart checks, and request hardware validation for a separately authorized trial. At day 90 record an approved placement trial or explain the continuing hold, including update, isolation, renewal and rollback evidence under the same demand assumptions.
- **Clean up.** Close kernels, discard scratch copies and session cards, and retain only the agreed synthetic decision metadata. On shared browsers use [FAQ → Reset progress](../index.html#faq) and verify the lesson marks cleared. The offline replay installs no models and creates no cloud resources.

## Advanced facilitation · 320 minutes outside the core

Use the core placement deck as the brief. Assign endpoint engineer, disconnected-site operator and continuity lead. Label the board “simulation”: these exercises do not install a model, certify a device or prove Azure Local performance.

1. **16–17, 125 min.** Produce a feasibility table with assumptions and headroom. Change one resource constraint. Require the rejected candidate and a version-specific recovery plan, not just a preferred model name.
2. **18–19, 120 min.** Stage the synthetic inventory. Withhold one required component and block acceptance. Restore it and stress workload concurrency. Ask which latency, resource and isolation measurements must be collected on the target device.
3. **20, 75 min.** Rehearse loss of a shared site. Identify the last complete recovery point, route work conservatively and reconcile queued work before reopening. An incomplete restore must not be treated as freshness.

Collect the placement justification, package acceptance record, capacity boundary and recovery decision. If the team assumes a network fallback, remove connectivity and rerun. Transfer to 36: distinguish missing local evidence from a genuine zero balance; preserve human review when disconnected.

## Optional monthly AI spend review · outside core hours

[Open the browser exercise](../index.html#portfolio) · [Record evidence](../decision.md) · [Source map](../NAVIGATOR.md)

After the 35-minute monthly review, use the separate 19 fixture. Nominate a site operator to remove one slot and a finance partner to verify standby cost. For a single outage day and 200 manual slots the lean plan costs $4,374 but misses 100 items. Test a failed spare: the fee remains even when the slot is unusable. Require a verified restoration and reconcile the backlog before reopening.
