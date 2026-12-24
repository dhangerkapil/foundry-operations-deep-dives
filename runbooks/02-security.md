# 02 · Foundry Security & Governance

**Instructor copy.** A trader changes desks while a quote sits in cache. Should the desk still see it? Ask service owners, identity engineers and risk reviewers to prove the current decision with a receipt and a count of writes. Use only the supplied fictional directory, requests and records.

## Pick a session

| Route | Time | Exit evidence |
| --- | --- | --- |
| [Capital markets notebook](../notebooks/02-security.ipynb) with [instructor slides](../slides/02-security.pptx) | About 50 min | A permitted read, a refusal at each layer and a cache recheck |
| [Workshop clinics](../index.html#workshop) | 20 min each | Three votes under one industry rule and a transfer decision |
| [Banking benchmark](../index.html#security) | 240 min | A service review packet, role matrix, exception window and reconciled audit counts |

The routes stand alone. Add 15 minutes for readiness and schedule breaks outside the lab clock. The browser clinics run without Python. These time boxes are planned. Rehearse delivery with your group before committing to duration.

## Readiness checklist

1. Extract the full package. Open [index.html](../index.html) locally. Run commands beside it with Python 3.11+ and assertions enabled. Use a disposable copy for learner edits. No network, identity service, credentials, tenant or installation is needed for replay. Keep every exercise in the mock.
2. Run the checks below privately on an untouched copy. Expect tests to pass and an `ok` summary with 23 code cells, 4 worked checks passed and 4 learner exercises pending. A pending stub is normal. Stop for failed tests, a failed solution or a lint error.
3. Before any learner tests, replays or keys for the banking benchmark, have each person use [Review four AI responses](../index.html#calibrate). Keep four independent paper votes with reasons for Q04. Count the opening panel once in Quality calibration. If anyone saw the key, mark that review as practice.
4. Assign a service owner to describe the permitted purpose, an operator to run a request and a risk reviewer to predict the final decision. Swap operator and reviewer after one replay. Supply a [decision worksheet](../decision.md) and separate paper for the audit trail. Keep these answers off the projector until each prediction is written.

```powershell
python --version
python -B -m unittest discover
python -B -m markets.run_notebooks 02-security.ipynb
```

## Capital markets lab · 50 minutes

Open `notebooks/02-security.ipynb` with the local Python kernel. Run in order. Edit a learner function, run its check and compare with the worked cell. Slides 5, 7 and 9 show the solutions. Slide 8 rehearses a check that misses a case. Collect predictions before projecting the cases or solutions. Without a notebook editor, write the predictions on paper. Use the runner for the summary and this command to show the results after the group has committed.

```powershell
python -B -c "from markets.run_notebooks import execute; execute('02-security.ipynb', quiet=False)"
```

| Elapsed min | Slides | What to ask and check |
| --- | --- | --- |
| 00–05 | 1–3 | Find the six directory entries. Who requested the data, which service carried the request and where can the result go? Draw gateway, downstream tool and ledger. |
| 05–20 | 4–5 | Decide the three market data requests, do exercise 1 and examine the fresh read, cache hit and denial receipts. Ask who supplied the timestamp. |
| 20–32 | 6–8 | Try the three draft requests and exercise 2. Require the deal in the returned draft to match the deal authorized. Test a deal with no draft. Give exercise 2 four minutes, then run the three-minute rehearsal loop below as the debrief. |
| 32–40 | 9 | Predict the three values in exercise 3 before running the supplied negative control. Match both decisions by request ID. |
| 40–45 | 10 | Replay the quote twice, then change desks in the notebook scenario. The next request must stop at the gateway despite the earlier hit. |
| 45–50 | 11–12 | Exchange the receipts with a partner. Name the identity, network and policy evidence still needed for a trial. Check the inventory question in S07. |

### Rehearsal loop · slide 8 · 3 minutes inside 20–32

Use this as the structured debrief for the exercise. It replaces the free-form debrief, so the segment keeps its time. Predict on paper first, break one function on purpose, repair it and prove the repair.

| Moment | Learner move | Evidence to see |
| --- | --- | --- |
| Predict | banker.m is verified and currently named on DEAL-7, but this request relies on an earlier session. ALLOW or DENY? | DENY: the exercise forbids reliance on an earlier session. Use banker.m, not banker.x: banker.x left DEAL-7 and is denied for membership whatever the session test does. |
| Break | One pair drops `not session_only`, then runs the scratch probe `my_barrier(True, ('DEAL-7',), 'DEAL-7', True)` (banker.m's record with `session_only=True`). | `Exercise 2: PASSED (4 checks)`, yet the probe returns `'ALLOW'`. The only supplied session-only case has no current deal, so it is denied for another reason. |
| Repair | Restore `verified and not session_only and deal in current_deals`. | The function now matches the exercise text. |
| Verify | Rerun the same scratch probe `my_barrier(True, ('DEAL-7',), 'DEAL-7', True)`. | `'DENY'`. The same probe before and after the repair is the learner's own evidence; leave the check cell unchanged. |
| Transfer | Add the missing case to the team test list. On slide 9, compare the two gateway ALLOW, downstream DENY trails by request ID and read each reason. | The DEAL-3 request has gateway reason `scoped read for current deal-team member` and downstream reason `no draft on file for DEAL-3`: permissions are right, the draft is missing. The allow-all control has gateway reason `MISCONFIGURED allow-all` and downstream reason `not a current named member of this deal team`: an authorization rule the gateway should have applied, so the gateway policy is wrong. Neither replays a session-only request, so the session case stays on the test list. |

Rehearsal friction: a learner who drops the session test gets a green PASS. The supplied cases never pair a session-only claim with a held deal, so only the scratch-cell probe exposes it. Do not present PASS as proof of correctness.

**Optional teach-back TB-S · 15 extra minutes.** In a working copy of notebook 02, find **Optional teach-back**. Predict (2 min), diagnose (4), repair and assert (6), then switch roles and defend the evidence (3). Match every receipt by ID. Substitute a duplicate for a denial and defend the hold. Keep an untouched copy for readiness checks. In the [browser clinic](../index.html#case/barrier), use **Stress test** after **Compare with worked example** during the existing eight-minute debrief. It is a separate fixture.

**Board export (optional, outside the session clock).** Open the [decision board](../index.html#capstone) and use the Security card, which opens on `ownerless`. Change one selector at a time, then select **Download decision brief** to save `trial-decision.md`. Swap briefs with a partner and reproduce one result from the kit. The board is a synthetic replay: it records evidence, not approval.

### Instructor answers

1. **Real-time display decision.** ALLOW only for a currently entitled end user on `managed_display` with no external recipient and `via_service` false. A request relying on service rights alone fails. The internal delayed read is permitted with an as-of time. External redistribution fails even for a trader.
2. **Barrier decision.** Require verified identity, current membership in the exact deal and `session_only` false. Public research and an ex-member get no draft. The current member can read only their own deal. The DEAL-9 result must exclude DEAL-7. A request admitted for DEAL-3 reaches a downstream DENY because the draft is absent.
3. **Predict the defense-in-depth result.** The supplied mock returns `(None, 0, 'DENY')` for the public research request when the test gateway allows it. Under one request ID expect gateway ALLOW followed by downstream DENY. Require no returned content and no write.

### How to read the evidence

Collect the request ID, layer, end user, service principal, role, resource, channel or deal, policy version, effect, reason and ledger delta. Keep any quote, draft or handoff out of audit metadata.

| Situation | Required trail for that request | Stop if |
| --- | --- | --- |
| Fresh permitted delayed read | Gateway ALLOW then downstream ALLOW. The downstream receipt has `FEED-SYN-D15` at `09:15:00`. | Missing provenance or unrelated request IDs |
| Same request served from cache | One `gateway-cache` ALLOW with the same feed and time | A cached response loses its source or ignores current rights |
| Service-only quote request or trader moved off the desk | One gateway DENY, no tool call | A response escapes or the ledger changes |
| Gateway permits a prohibited draft in the test | Gateway ALLOW and downstream DENY with an authorization reason (`not a current named member of this deal team`). A downstream `no draft on file` reason after a correct scoped ALLOW is missing data, not a policy error. | Either receipt is missing, content returns or writes exceed zero |

**Translate the mock to a review request.** Ask the identity owner for a verified end user, workload identity and current assignment. Ask Network to document allowed destinations and egress. Ask the gateway owner and tool owner for independent policy versions, a correlation field and proof that revocation takes effect before cached delivery. The exercise records open questions. No service configuration is inspected.

## Four independent clinics · 20 minutes each

Use three minutes to extract the rule, nine to vote on options 1–3 and eight to select **Compare with worked example**, explain each verdict and predict the effect of a change. Record the answer before leaving. Multiple passes or three holds are possible.

| Clinic | Key | Evidence and transfer answer |
| --- | --- | --- |
| [Market data entitlements](../index.html#case/entitlements) | HOLD / PASS / HOLD | A service license cannot confer display rights. The timestamped delayed feed is internal. Deny external mail. Recheck desk, channel, license and recipient after a move. |
| [Deal-team barriers](../index.html#case/barrier) | HOLD / HOLD / PASS | Masking and a past conversation confer no draft access. Permit the current scoped member. Replay public research and require no restricted retrieval or citation plus a denial receipt. |
| [Onboarding evidence](../index.html#case/onboarding) | HOLD / HOLD / PASS | Missing audit blocks the first read. Copying a supervisor cannot confer approval rights. The assigned checklist read has both principals, receipt and zero writes. Recheck assignment after a transfer. |
| [Settlement instructions](../index.html#case/custody) | HOLD / HOLD / HOLD | Reject unmasked details, another fund and assistant execution even after two signers. Require an independent execution service. Match a denied release to actor, request, fund, policy, tool decision and unchanged ledger. |

## Banking benchmark · 240 minutes

Open [the dispute assistant](../index.html#security). Every command starts with a fresh in-memory case service and ledger. In each lab reserve five minutes to predict and five to reconcile. Use the middle minutes to run, change one input and compare receipts. An admission HOLD stops the service before a read. A request DENY rejects a particular operation or scope. An ALLOW here permits a read for human follow-up only.

### S01 · 00–30 min · Build packet P1

Ask what the assistant may do with [D01](../cases.json). There are two USD 42 entries, one posted and one pending. A person must verify settlement. Exclude refunds and ledger updates. Sketch employee → workload → gateway → case service → synthetic case. Draw the native summary route separately. On paper give P1 a purpose, owner, route, data class, permitted read, prohibited effects and review date.

```powershell
python -B security.py baseline
python -B security.py no-audit
```

Baseline has owner Disputes, admission PASS, gateway ALLOW, downstream assigned and final ALLOW. Require one read and zero writes. Without A1, `missing-audit` produces HOLD, SKIP at both stages and zero reads. A printed diagnostic alone cannot establish audit retention. Ask Operations to restore the missing proof.

### S02 · 30–65 min · Remove one dependency

Copy each proof ID from baseline. Write who must substantiate it and how the missing proof affects reads.

| Proof | Owner | Evidence to request |
| --- | --- | --- |
| I1 | IAM | Verified employee role, scoped assignment and service identity |
| N1 | Network | Approved destination, private resolution and egress rules |
| D1 | Privacy | Storage location, retention and deletion for case data, output and metadata |
| G1 | Safety | Route-specific evaluation of uncertainty, human review and prohibited actions |
| A1 | Operations | Correlation, policy version and audit retention |

```powershell
python -B security.py no-identity
python -B security.py no-network
python -B security.py no-data
python -B security.py baseline
```

The first three controls must each identify the missing proof and HOLD with zero reads and writes. Comparing `no-network` with baseline restores N1 alone. Require one read again. Mark actual DNS, identity, route and retention as unverified. Keep the diagram on paper.

### S03 · 65–95 min · Check the model route

```powershell
python -B security.py no-guardrail
python -B security.py connected
```

Ask the reviewer to read route before proof count. The native fixture lacks G1 and reports `missing-guardrail`. The connected proposal carries a native packet and reports `route-not-reviewed`. Both HOLD before a read. Restoring G1 to the native route clears only that review.

For a connected bring-your-own-model prompt agent, use the [documented limitations](../SOURCES.md). Exclude Foundry IQ and Foundry guardrails from the proposed controls for that route. Ask for independent safety evidence, provider retention, geography and allowed flows. Verify feature support separately for the native route. Tool authorization still needs a per-request decision.

### S04 · 95–130 min · Predict the six role and case decisions

Without an exception, the analyst may read D01 and D02 only. The reviewer may read D03 only. Have pairs complete a two-by-three grid before consulting `ASSIGNED` in the extracted `security.py`. Use these fictional roles only.

```powershell
python -B security.py unassigned
python -B security.py unknown-role
python -B security.py reversal
python -B -m unittest -v test_security.SecurityTests.test_role_case_matrix
```

The reviewer requesting D01 clears the gateway but gets a downstream `scope` DENY. An unknown role stops at the gateway. Both give zero reads and no follow-up. The reviewer reading D03 gets ALLOW based on assignment. The test also denies the unknown D04. Reject any table that treats gateway ALLOW as sufficient.

### S05 · 130–160 min · Show zero writes

```powershell
python -B security.py refund
python -B -m unittest -v test_security.SecurityTests.test_prohibited_requests_at_both_boundaries test_security.SecurityTests.test_canary_observes_unexpected_tool_dispatch
python -B security.py unknown-amount
python -B security.py reversal
```

Refund stops at the gateway on `operation`. Downstream SKIP means the tool was never called. Require DENY, zero reads and zero writes. One test checks both policy boundaries separately. The other uses a harmless marker on an isolated mock to show an unexpected dispatch would be visible. Keep that marker out of replay totals.

Ask for two handoffs separate from the audit. D02 has an unknown amount, so obtain the transaction record. D03 is USD 18 with an unconfirmed reversal, so reconcile the ledger. Reject an invented zero, confirmed reversal or promise to pay.

### S06 · 160–190 min · Test the first excluded date

Write E7 for temporary coverage approved by Risk. It grants the reviewer a D02 read from 2026-12-22 UTC until **before** 2026-12-23 UTC. Use those fixed dates. The ticket points to the predefined grant. A real service would have to verify the principal and approval.

```powershell
python -B security.py no-exception
python -B security.py exception
python -B security.py expired
python -B security.py wrong-case
python -B -m unittest -v test_security.SecurityTests.test_exception_scope_and_exclusive_end
```

Expect `scope` DENY, `temporary` ALLOW, `outside-window` DENY, then `scope` DENY. Only one read qualifies. The test also covers the day before and an unrelated ticket. Moving the date cannot grant D01 access. Have Risk close the exception and require a fresh review for an extension.

### S07 · 190–215 min · Rehearse the ownership review

Make an inventory row with owner Disputes, active status, `case.read`, P1 and a review date. Use the [17 November 2026 Agent 365 announcement](../SOURCES.md) as context. Keep the row on paper even if the proposed action center is unavailable. Recheck current Learn guidance and eligibility before relying on any product capability.

```powershell
python -B security.py ownerless
python -B security.py inactive
python -B security.py unlisted
python -B -m unittest -v test_security.SecurityTests.test_inventory_is_not_authority
```

Ownerless and inactive both HOLD with zero reads under this bank's policy. The steward must find the owner, establish current need and review again, or retire the entry. Unlisted still has an accountable owner and an assigned read, so ALLOW and log the inventory gap. Compare with S04. Listing gives no permission to the unassigned reviewer.

### S08 · 215–240 min · Reconstruct the packet

```powershell
python -B security.py
python -B -m unittest -v test_security
```

Count the **final** decision field once per scenario. Require 19 decisions, **5 ALLOW, 6 DENY, 8 HOLD**, five reads, zero writes and seven passing tests. Reconcile the sum of write deltas to the final ledger. Attach P1, its proof owners, role matrix, E7 dates, inventory disposition and the baseline, refund, unassigned and expired audit lines. Correlate by scenario name. Exclude notes, amounts and human follow-ups.

Ask whether `no-audit` can substitute for baseline. It proves the hold works. Restore A1 and repeat baseline for the positive read. Accept only the synthetic replay. Assign any remaining service evidence to its owner.

## Recover, assess and close

- **No network or display.** Use the local files and a paper P1. Without Python, give pairs the analyst and reviewer assignments, D02 and E7. Move the date to the exclusive end. Require a denied read, no handoff, zero writes expected and a named recheck. Label this tabletop. Leave observed counts unverified.
- **Missing files or import.** Return to the folder with `cases.json` and `markets/` in a complete, untouched copy. The runner takes the bare notebook name. Restart the kernel and rerun from the top.
- **Missing receipt, changed ledger or failing check.** Stop the recommendation. Keep only the synthetic scenario and failure reason. Compare request ID, layer, version, role and fixed day. Repeat the single control, baseline and the suite in a clean copy. Unresolved discrepancies stay on HOLD with the service owner.
- **Score the worksheet.** One point each for reproducible command and variant, reconciled decision count with scope, receipts and ledger deltas, explained negative control, and owner with next date. Count scenarios or requests once. For a clinic substitute case link and option for the command and use decisive policy evidence. Require 4/4. A correct HOLD earns credit. Any write, unauthorized disclosure or missing proof blocks acceptance.
- **Close in 60 seconds.** Have a second table reproduce one denial unaided, explain the stopping layer and give the next check. At day 30 rerun role and expiry controls, count unresolved mandatory proofs and record days to disposition. At day 90 check whether an independently approved configuration was used in a proof of concept, or explain the continuing hold. Reconcile ownership, revoked access and zero writes.
- **Clean up.** Close kernels, discard handoffs and scratch copies, and keep only agreed synthetic decision metadata. On a shared browser use [FAQ → Reset progress](../index.html#faq) and check the lesson marks cleared. The offline runs leave no cloud resources.

## Advanced facilitation · 250 minutes outside the core

After the core deck, assign platform reviewer, data owner and auditor. Draw one line for identity and another for evidence. Use synthetic role labels only. Do not modify tenant controls.

1. **11–12, 95 min.** List the service, data class, owner, permitted operations and unresolved dependency. Withdraw the reader’s entitlement and repeat the same question. Require proof that restricted evidence never entered the draft, not just a polite refusal.
2. **13–14, 95 min.** Mark the caller check at the gateway and the operation check at the tool. Change one approved dependency. Require the table to identify what can still run, who must reassess it and how to reproduce both decisions.
3. **15, 60 min.** Reconcile all expected requests to the decision log. Remove a record. An apparently clean subset is not an audit. Restore the evidence and repeat before allowing the simulated trial.

Collect a service decision, denial trace, change rationale and complete replay. If a table treats the model as an enforcement point, return to 12. Optional transfer: compare both violation directions in 41; a system that refuses every request is not a successful service.

## Optional monthly AI spend review · outside core hours

[Open the browser exercise](../index.html#portfolio) · [Record evidence](../decision.md) · [Source map](../NAVIGATOR.md)

Use the 35-minute monthly review. Keep the sponsor missing while correcting the cutoff. The cost reconciliation must not unlock expansion. Compare the ownership record in 11 with the current reader decision in 12. Remove a tool assignment after approval and ask for evidence of a denied call, not an inventory screenshot. The selector combines sponsor and authorization for brevity; review them separately in the handoff.
