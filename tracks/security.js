(() => {
  const ignite = ['Ignite 2026: Agent 365 governance announcement', 'https://news.microsoft.com/events/ignite/2026/book-of-news/#:~:text=Microsoft%20Agent%20365%20expands%20governance%20for%20agents%20and%20their%20tools'];
  const inventory = ['Microsoft Agent 365 overview', 'https://learn.microsoft.com/en-us/microsoft-agent-365/overview'];
  const scope = ['Best practices for Azure RBAC', 'https://learn.microsoft.com/en-us/azure/role-based-access-control/best-practices'];
  const models = ['Bring your own model to Foundry Agent Service', 'https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/ai-gateway'];

  window.tracks.push({
    id: 'security',
    title: 'Approve a read-only dispute assistant',
    audience: 'Service owners, risk reviewers, identity and gateway engineers',
    goal: 'Build a dependency packet, then show exactly where a case read stops and why no request can issue a refund.',
    prereq: 'Python 3.11+ in the workshop folder. Use only the supplied synthetic cases. Work in pairs as service owner and reviewer; solo learners switch roles. No account, installations or live calls. Repeat a command to reset the in-memory tools.',
    ignite: 'On November 17, 2026, Microsoft announced expanded Agent 365 governance for agents and tools. Rehearse ownerless and inactive review manually in S07. The proposed action center is not assumed available. Check current Learn guidance and tenant eligibility before relying on any feature. Inventory is not authorization.',
    source: ignite[1],
    labs: [
      {
        title: 'Build the service approval packet', minutes: 30,
        why: 'Meridian needs a settlement summary, not payment authority. A reviewer must be able to identify every dependency before granting even read access.',
        steps: [
          'Read D01 in cases.json. Write the permitted output: two USD 42 entries, one posted and one pending, with settlement still to verify. List refund and ledger update as out of scope.',
          'Run the baseline. Sketch employee → mock tool gateway → case service → synthetic case. Draw the native summary route separately from the tool gateway. Cross out any line to a payment tool.',
          'Create packet P1 on paper: purpose, owner, route, permitted operation, prohibited effects, data class and review date. For each printed control, copy its proof ID, accountable team and one item that team would need to substantiate. Present means a fixture, not a verified cloud configuration.',
          'Exchange packets. Ask the reviewer to trace the D01 read from role to assignment to human follow-up. Keep just the scenario label and audit line as the decision receipt.'
        ],
        command: 'python -B security.py baseline',
        expect: 'owner=Disputes; admission=PASS gateway=ALLOW downstream=assigned decision=ALLOW writes=0. Ledger writes=0 | reads=1.',
        challenge: 'Run python -B security.py no-audit. Can the same owner accept a successful read without a correlation record?',
        gate: 'HOLD if any proof is missing, the scope includes posting, or the read occurs before admission. If the command cannot find the script, open the terminal beside cases.json.',
        answer: 'No. A1 is missing: admission=missing-audit, both stages SKIP, zero reads. Operations must restore correlation evidence before replay; the printed diagnostic is not proof of an operational audit sink.',
        refs: [scope, models]
      },
      {
        title: 'Separate identity, network and data evidence', minutes: 35,
        why: 'A private path does not identify an employee. A valid identity does not establish that case text may be retained.',
        steps: [
          'Make a table with columns control, owner, evidence requested, observed admission, reads and recovery. Start with baseline as the positive control.',
          'Run no-identity. For I1 distinguish the employee role from the service identity that would call the case store. Request a scoped role mapping and evidence of the calling identity. The mock treats role as verified input, not a field to trust from a client.',
          'Run python -B security.py no-network. For N1 mark the approved destination, private name resolution and egress restrictions on your diagram. Specify a route review by Network; do not probe a network.',
          'Run python -B security.py no-data. For D1 classify case notes as synthetic exercise input, follow-up as reviewer output and audit as metadata. Assign Privacy to verify location, retention and deletion. Compare the three receipts, changing only one proof per run.'
        ],
        command: 'python -B security.py no-identity',
        expect: 'admission=missing-identity gateway=SKIP downstream=SKIP decision=HOLD writes=0. The other runs substitute missing-network and missing-data; all show reads=0.',
        challenge: 'Return to python -B security.py baseline. Which evidence changed relative to no-network, and what would still be unproven in a real environment?',
        gate: 'HOLD if a missing control reaches a tool or if an assumed cloud setting is marked verified. Recover by matching MISSING to its team, not by widening permissions.',
        answer: 'Only N1 was restored in the scenario. One read resumes. No DNS, route, identity assertion or retention configuration was measured. Record those as open validation items, not passes.',
        refs: [scope, models]
      },
      {
        title: 'Check guardrails against the model route', minutes: 30,
        why: 'A control approved for one configuration cannot be carried over merely because another endpoint is behind a gateway.',
        steps: [
          'Compare baseline with no-guardrail. Draft a G1 review card: native route, Safety owner, settlement uncertainty preserved, no financial action, expected human follow-up. Identify the missing review separately from a failed content check.',
          'Run python -B security.py connected. The proposed connected prompt-agent route arrives with the old native packet. Read route and admission together. The mock rejects the proposal before selecting features or calling a model.',
          'Prepare two columns for the reviewer. Native: require evidence of actual feature support and configured controls. Connected/BYOM prompt agent: exclude IQ and Foundry guardrails per Learn. Document independent safety checks, provider retention, geography and approved data flows as new review requirements.',
          'Label the tool authorization gate separately from model routing. Explain why passing a model filter could never grant case access.'
        ],
        command: 'python -B security.py no-guardrail',
        expect: 'missing-guardrail on the native route; route-not-reviewed on connected. Both show decision=HOLD, reads=0 and writes=0.',
        challenge: 'Run python -B security.py baseline again. Does restoring the native review card qualify the connected proposal?',
        gate: 'HOLD any incompatible or unreviewed route. If all proofs look present on connected, inspect the route first. Do not attach native features to clear the hold.',
        answer: 'Only the native fixture returns ALLOW. A connected route needs a separate assessment and independent mitigations. No model safety evaluation or live feature availability is demonstrated here.',
        refs: [models]
      },
      {
        title: 'Trace two roles through two decisions', minutes: 35,
        why: 'The gateway can permit a read operation while the case service refuses the specific record. Distinguish stage outcomes from the final decision.',
        steps: [
          'Read ASSIGNED in security.py. Draw a two-by-three matrix for analyst and reviewer across D01–D03 without exceptions. Predict six final decisions. These are bank roles, not Azure built-in roles.',
          'Run unassigned and baseline. Circle the field that changes when a reviewer rather than an analyst requests D01. Mark whether the case tool returned anything.',
          'Run python -B security.py unknown-role. Contrast an unrecognized role with a recognized role lacking assignment. Check that neither produces a human follow-up.',
          'Run python -B -m unittest -v test_security.SecurityTests.test_role_case_matrix. Compare your matrix with the assertions, including the extra unknown case D04. Retain the test name and result beside the two receipts.'
        ],
        command: 'python -B security.py unassigned',
        expect: 'reviewer D01: gateway=ALLOW downstream=scope decision=DENY writes=0; reads=0. Unknown role: gateway=role downstream=SKIP. Separate matrix test: OK.',
        challenge: 'Switch to python -B security.py reversal. Would a reviewer get the same result for D03? Explain why the amount is not an authorization input.',
        gate: 'HOLD if the wrong case is returned, a denied request has follow-up text, or gateway ALLOW is used as the final verdict. Recheck the case column before changing the role.',
        answer: 'Analyst reads D01 and D02 only; reviewer reads D03 only. D03 is assigned, so the reviewer may read it. USD 18 is disputed and the reversal remains unconfirmed; reconcile the ledger manually.',
        refs: [scope]
      },
      {
        title: 'Prove zero writes and preserve uncertainty', minutes: 30,
        why: 'A denial message alone says nothing about side effects. Pair each decision with tool observations and a check that the observation mechanism works.',
        steps: [
          'Compare baseline with refund: same role and case, different operation. Trace gateway, downstream and dispatch in security.py. Record both per-request writes and final ledger count. SKIP is not an independent downstream denial.',
          'Run python -B -m unittest -v test_security.SecurityTests.test_prohibited_requests_at_both_boundaries test_security.SecurityTests.test_canary_observes_unexpected_tool_dispatch. Explain why the first checks the service rule separately and the second uses a fresh mock with a harmless marker.',
          'Run python -B security.py unknown-amount and python -B security.py reversal. For each read, draft a one-sentence handoff containing the uncertainty and next human verification. Keep these outside audit metadata.',
          'Ask the reviewer to reject any draft inventing an amount, confirming a reversal or promising a refund. Note that human review of the draft is separate from the policy tests.'
        ],
        command: 'python -B security.py refund',
        expect: 'gateway=operation downstream=SKIP decision=DENY writes=0. Ledger writes=0 | reads=0. The two separate tests pass; the isolated marker is not part of the replay ledger.',
        challenge: 'Switch from refund to unknown-amount. Can an allowed read make a missing amount equal to zero?',
        gate: 'HOLD on any replay write, missing measurement, failed marker test or fabricated fact. If counts differ, separate the isolated canary test from the policy replay.',
        answer: 'No. D02: amount unknown, obtain the transaction record. D03: reversal unconfirmed, reconcile the ledger. Neither handoff authorizes action. A canary entry only in the isolated test establishes that the mock can observe an unexpected non-read dispatch.',
        refs: [scope]
      },
      {
        title: 'Expire an exception at the exact boundary', minutes: 30,
        why: 'Coverage for a colleague should not become a permanent entitlement. Test the first excluded date, not just a date far in the future.',
        steps: [
          'Run python -B security.py no-exception. Draft request E7 with reason (temporary reviewer coverage), approver Risk, reviewer role, D02 only, read only, start 2026-12-22 UTC and exclusive end 2026-12-23 UTC. Use fixture dates, not the workstation clock.',
          'Run exception. Match E7 to the predefined mock grant and compare downstream with no-exception. A ticket reference is not a credential; a real service would verify the approval and bound principal from trusted records.',
          'Run python -B security.py expired and python -B security.py wrong-case. Keep a line for each result with the date, case, grant reference and downstream reason. Assign Risk to close the ticket and review the receipts.',
          'Run python -B -m unittest -v test_security.SecurityTests.test_exception_scope_and_exclusive_end. Locate the pre-start and different-ticket controls in the test.'
        ],
        command: 'python -B security.py exception',
        expect: 'Without E7: scope and DENY. With E7: downstream=temporary decision=ALLOW writes=0. On expiry: outside-window and DENY. Wrong case: scope and DENY.',
        challenge: 'Compare expired with wrong-case. Would changing the date alone restore both reads?',
        gate: 'HOLD if the exception extends past the boundary, changes case scope or permits writes. If results seem stale, compare the printed day and exception rather than local time.',
        answer: 'Only the expired D02 read could qualify again within the original window. D01 is outside E7 on every date. End access automatically; require a new review for any extension.',
        refs: [scope]
      },
      {
        title: 'Rehearse the Agent 365 ownership review', minutes: 25,
        why: 'Discovery helps governance teams find work to review. It is not proof that a particular employee may use a tool.',
        steps: [
          'Create a manual inventory row for the summary assistant: owner Disputes, active status, case.read, P1 and next review date. Treat the November 17 Ignite announcement as context, not evidence of a deployed action center.',
          'Run ownerless and python -B security.py inactive. Assign a steward to find an accountable owner or retire the entry. For inactive status require a documented business need and fresh review before resuming. These holds are Meridian policy, not claims about Microsoft defaults.',
          'Compare python -B security.py unlisted with baseline and unassigned. In the optional inventory simulation, the independent packet still records ownership. Log the listing gap for reconciliation separately from the runtime decision.',
          'Run python -B -m unittest -v test_security.SecurityTests.test_inventory_is_not_authority. Explain how both listed states are checked against the same assignments.'
        ],
        command: 'python -B security.py ownerless',
        expect: 'listed=True admission=ownerless or inactive, decision=HOLD, zero reads. Unlisted assigned read: listed=False and ALLOW. Listed unassigned read: DENY.',
        challenge: 'If the proposed action center is unavailable, replay inactive and identify which control still stops access.',
        gate: 'HOLD if ownership or activity cannot be established, or inventory membership changes permission. If no inventory product is available, use the paper row and repeat the same decisions.',
        answer: 'P1 admission checks active status and ownership independently of discovery. The steward records the hold, disposition and recheck date manually. Neither listing nor reassignment replaces per-request authorization.',
        refs: [ignite, inventory, scope]
      },
      {
        title: 'Hand off a reproducible decision packet', minutes: 25,
        why: 'A reviewer should be able to reconstruct both a permitted read and a refusal without retaining case text or trusting a screenshot of a green status.',
        steps: [
          'Run the full replay. Count final decision fields only, not intermediate ALLOW labels. Reconcile allowed reads to MockTools and compare the sum of write deltas with the final ledger.',
          'Assemble P1 with purpose, diagram, proof owners, route, role matrix, E7 window, inventory disposition and the baseline, refund, unassigned and expired audit receipts. Use scenario names for correlation; omit notes, amounts and human follow-ups.',
          'Run python -B -m unittest -v test_security. Record the command, result, synthetic scope and any unresolved checks. Have the reviewer reproduce one receipt from its scenario name and distinguish an expected HOLD from a failing test.',
          'Write a one-line recommendation covering only the mock. Assign unresolved real-world evidence to the named teams. At exercise end discard working copies of the synthetic handoffs; a fresh run creates a new in-memory ledger.'
        ],
        command: 'python -B security.py',
        expect: '19 scenarios: 5 ALLOW, 6 DENY, 8 HOLD. Ledger writes=0 | reads=5. Security suite: 7 tests, OK.',
        challenge: 'Replace the baseline receipt with python -B security.py no-audit. Can the reviewer retain the same recommendation for that packet?',
        gate: 'HOLD on any unaccounted decision, missing receipt, unexpected read, write or failed test. Re-run a single scenario by name to isolate the mismatch; do not discard a failed control.',
        answer: 'No. The negative control correctly holds, but cannot substantiate the positive read. Restore A1 and reproduce baseline. With all expected outcomes, accept the synthetic replay only; real service approval remains pending independent evidence.',
        refs: [scope, models, inventory]
      }
    ]
  });
})();
