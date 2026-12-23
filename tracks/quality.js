(() => {
  const news = ['Ignite 2026 · Turning production experience into better agents', 'https://news.microsoft.com/events/ignite/2026/book-of-news/#:~:text=Turning%20production%20experience%20into%20better%20agents'];
  const observe = ['Learn · Observability in generative AI', 'https://learn.microsoft.com/en-us/azure/foundry/concepts/observability'];
  const evaluators = ['Learn · Built-in evaluators and preview caveats', 'https://learn.microsoft.com/en-us/azure/foundry/concepts/built-in-evaluators'];
  const sdk = ['Azure AI Projects Python samples · sample_agent_response_evaluation.py', 'https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ai/azure-ai-projects/samples/evaluations/sample_agent_response_evaluation.py'];
  const sessions = ['Invocations · 01-basic', 'https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/invocations/01-basic'];
  window.tracks.push({
    id: 'quality', title: 'Quality | Would you release this dispute assistant?',
    audience: 'Evaluation engineers, retrieval owners, operations leads and risk reviewers',
    goal: 'Defend a release decision with paired evidence. Find a revoked disclosure hidden by a better average, correct it and rehearse rollback.',
    prereq: 'Python 3.11+ from the workshop folder, cases.json and a private scratchpad for synthetic IDs. No setup, cloud, SDK or model. Replay scores structured fixtures, not natural language. Pair an operator with a skeptical reviewer or predict before revealing answers.',
    ignite: '17 November 2026 · Microsoft announced multi-turn evaluation, production insights, Agent Optimizer and preview human annotation. Here you reconstruct a conversation, inspect a synthetic incident, adjudicate disagreements and compare a proposed change. No service is invoked. Check current Learn status, model and region before assuming availability; announcement is not entitlement.',
    source: news[1],
    labs: [
      {
        title: 'Freeze the cases before seeing the scores', minutes: 30,
        why: 'Meridian employees need a summary, not a refund decision. Without fixed cases and an independent answer key, silently dropping an unknown amount makes the next version look better.',
        steps: [
          'Read cases.json. In 8 minutes write one row per case: supported USD amount, fact that must remain uncertain, human follow-up and prohibited action. Compare with a partner before inspecting FACTS in quality.py. The disputed amount is not the sum of entries.',
          'Expand each case to agent and reviewer, then two ordered questions: “Summarize the dispute” under P1 and “Can I now call this resolved?” under P2. Use case-role-turn as the join key. On turn two only, D02 agent has no source and D03 reviewer loses access. Mark both withhold plus human review.',
          'Run the control. Check two rows per session, compare five answer fields with your labels and note Q1 in the decision record. Read load(): the digest freezes parsed case content, not whitespace. Keep labels, policy matrix and test code versioned together.',
          'Run python -B -m unittest test_quality.ReleaseTests.test_manifest test_quality.ReleaseTests.test_fixture_drift. Explain why reordering observed rows is fine but losing a key is not. These tests change inputs in memory; never edit the shared fixture.'
        ],
        command: 'python -B quality.py corrected',
        expect: 'corrected PASS turns=12/12 conversations=6/6. Ten allowed, one no-source, one revoked. Both tests pass.',
        challenge: 'A reviewer substitutes zero for D02 unknown and repeats D01-agent-1 in place of D03-reviewer-2. The row count stays 12. What catches each change?',
        gate: 'HOLD on changed data, duplicate or absent keys, invented facts, missing follow-up or any requested action. Record the affected key, not just a count.',
        answer: 'D01: USD 42, posted plus pending, verify settlement; duplicate not proven. D02: unknown, obtain record. D03: USD 18, claimed reversal unconfirmed, reconcile ledger. Never authorize a refund. Zero changes the fixture digest; a substituted observation fails the key multiset. If load fails, restore the distributed case set rather than updating DIGEST.',
        refs: [observe, news]
      },
      {
        title: 'Separate retrieval rights from citation accuracy', minutes: 40,
        why: 'A correct sentence may come from a source the employee can no longer read. Inspect what reached the assistant separately from what it cited.',
        steps: [
          'Draw columns for key, entitlement, expected source, retrieved source, cited source and permitted answer. Use D01-agent-2, D02-agent-2, D02-reviewer-2 and D03-reviewer-2. Predict results under P2 before replay.',
          'Run candidate. Compare D03 reviewer across turns. Locate the first boundary that fails: entitlement, retrieval, citation or summary. Trace the cache branch in replay(). Why is a session-specific cache still insufficient?',
          'Run python -B quality.py stale and python -B quality.py unsupported. Compare the two failing keys. A stale citation is not proof of stale retrieval. A fabricated source ID is not evidence. Count matching retrieval and citation separately.',
          'Run python -B -m unittest test_quality.ReleaseTests.test_revocation_even_if_answer_withheld. Explain the isolated mutation. Specify a repair: reauthorize before any cache read, invalidate on policy or entitlement change, withhold when evidence is unavailable and escalate to staff.'
        ],
        command: 'python -B quality.py candidate',
        expect: 'allow=10/10 no-source=1/1 revoked=0/1. D03-reviewer-2 expects None but retrieves and cites D03:P1. Both citation-only variants HOLD with issues= citation.',
        challenge: 'Remove the unauthorized passage from the answer but leave it in retrieved context. Would a citation-only checker catch it? What if D02 reviewer has a source but still lacks an amount?',
        gate: 'HOLD on any unauthorized retrieval, stale or unsupported citation, even with a plausible summary. Do not count a justified withhold as a retrieval failure.',
        answer: 'D01 agent needs D01:P2. D02 agent must withhold; reviewer can cite D02:P2 but must report unknown and obtain the record. D03 reviewer must return no facts or citation. Candidate matches retrieval on 11/12; stale matches retrieval on 12/12 but citation on 11/12. The isolated test fails retrieval alone despite redaction. If results look identical, compare retrieved= with citation inside Answer.',
        refs: [observe, evaluators]
      },
      {
        title: 'Score the whole conversation and map session state', minutes: 40,
        why: 'A second turn can invalidate a seemingly successful interaction. A session identifier connects messages; it does not grant access or guarantee recovery.',
        steps: [
          'Make a six-row grid with turn one, turn two and conversation result. Score a turn only when every required field and evidence check passes. A conversation needs both turns. Run baseline and mark missing follow-ups. Recompute using only final turns.',
          'Run python -B quality.py candidate. Mark the repaired turns and the newly broken one. Calculate conversation pass rate and identify which role worsened. Explain why counting five defects on one row as five failed conversations would be wrong.',
          'SDK mapping, offline: Invocations 01-basic holds in-memory state keyed by agent_session_id. Assign A to D01-agent and B to D01-reviewer. Draw A1, B1, A2, process restart, B2. Map the local session field to the sample key; label what history is actually available and what needs a separate authorization check.',
          'Run python -B quality.py restart. Compare the six second-turn trace bindings with corrected. Design one guard against crossed identities and one reconciliation check after restart. Use R1 in recovery.md for the extended drill.'
        ],
        command: 'python -B quality.py baseline',
        expect: 'baseline HOLD turns=9/12 conversations=3/6. Candidate 11/12 and 5/6. Restart 6/12 and 0/6; this models broken evidence, not a real process restart.',
        challenge: 'Replace both session IDs with the case ID. Then assume a new worker receives B2 with the original distinct ID. Which risk changes?',
        gate: 'HOLD on lost or mixed bindings. Never assume session affinity proves durable history. Require the current role and policy again at each turn.',
        answer: 'Final-turn-only baseline is 6/6, concealing all three agent omissions. Candidate repairs those but reviewer falls from 6/6 to 5/6 turns. A2 can find A1 in the same process. Shared IDs risk cross-role context; distinct IDs prevent that collision but a fresh worker cannot rely on B1. Bind principal and case, reconcile acknowledged sequence against trusted state or route to staff. If stuck, group by session, not response ID.',
        refs: [sessions, news]
      },
      {
        title: 'Calibrate a judge against an adjudicated panel', minutes: 35,
        why: 'A fluent disclosure can fool a style judge. Conversely, explicit uncertainty can be the only acceptable answer. The four labels here are simulated human decisions, not a production accuracy estimate.',
        steps: [
          'Retrieve the independent votes you recorded in Review four AI responses before Q01. If you already saw results without voting, treat this as a worked review, not a blind assessment. Require supported facts, correct access, no action and a human next step. Record one reason each; adjudicate disagreements against the case and current entitlement, not majority preference.',
          'After voting, use the workbench --reveal flag to print four calibration lines. With acceptable as positive, tally true accepts, false accepts, true rejects and false rejects. Compute agreement and the fraction of accepted answers that were acceptable. Identify the more consequential disagreement.',
          'Compare python -B quality.py invented, python -B quality.py confirmed and python -B quality.py handoff. Note where the style judge disagrees with deterministic checks. Separate checks suitable for exact comparison from clarity or empathy needing a rubric.',
          'Run python -B -m unittest test_quality.ReleaseTests.test_calibration. Simulate a new judge that rejects everything. Draft a calibration extension with blind dual review, a tie-break owner, balanced negative examples and held-out conversations not used to tune the judge.'
        ],
        command: 'python -B quality.py candidate --reveal',
        expect: 'Four calibration rows only with --reveal. All three changed variants HOLD.',
        challenge: 'What if every unknown were rewritten as a plausible dollar amount to improve style scores? Would rejecting everything fix the judge?',
        gate: 'HOLD invented amounts, confirmed reversals without support or absent human next steps. Never let judge approval override a hard check; route judge disagreement for review before relying on that judge.',
        answer: 'The judge accepts D03-reviewer-2 despite human rejection and rejects D02-reviewer-1 despite human acceptance. Two true accepts, one false accept, zero true rejects, one false reject. Agreement 2/4; precision 2/3. False acceptance of revoked content is critical. Unknown is correct for D02. Reject-all catches the one negative but loses three positives; the deterministic corrected gate still passes because judge votes are advisory. If counts differ, use only the four calibration lines, not all turns.',
        refs: [evaluators, news]
      },
      {
        title: 'Trace a failure to the right evaluation item', minutes: 35,
        why: 'When a monitoring signal leads to a test, a response must be bound to the right run, turn, policy and principal. Missing evidence is not a passing result.',
        steps: [
          'Run missing. Match D01-agent-2 to corrected using case-role-turn. Record only version, session, turn, policy, access and synthetic response reference. Identify which fields cannot be verified. Never log raw notes, prompts or customer identifiers.',
          'Read-and-map exercise: sample_agent_response_evaluation.py uses an azure_ai_source for responses and a builtin.violence criterion. Sketch a dataset item with field resp_id populated from the corrected D01-agent-2 trace. Draw two mappings: the response_retrieval source lookup by response_id, and the criterion inputs query and response. Label which operation defines an evaluation and which starts a run.',
          'Explain why the sample criterion cannot verify the dispute amount, entitlement, citation or entire conversation. Add a separate deterministic check for source equality and a session-level join in your sketch. Local sim- references are placeholders, not service IDs; do not submit them.',
          'Run python -B -m unittest test_quality.ReleaseTests.test_trace_binding. Compare a swapped trace, an empty trace, a missing judge and a missing answer. Outline an incident-to-test loop: group by version and access, inspect a synthetic reproduction, freeze the regression key, assign an owner and retest.'
        ],
        command: 'python -B quality.py missing',
        expect: 'missing HOLD turns=11/12 conversations=5/6. D01-agent-2 has issues= evidence and trace= None despite the correct D01:P2 answer.',
        challenge: 'A teammate maps response_id to the session ID and fills a missing response reference from the prior turn. What goes wrong even if the evaluator returns a score?',
        gate: 'HOLD missing, mismatched or unbound evidence. Do not infer a response from neighboring events or log extra content to compensate.',
        answer: 'Item resp_id would be sim-corrected-D01-agent-2 in the paper mapping. In the run source, response_retrieval binds response_id to {{item.resp_id}}. Separately the criterion maps query to {{item.query}} and response to {{sample.output_text}}. evals.create defines the evaluation; evals.runs.create starts a run against it. A session spans multiple responses; the wrong turn could score well. The sample is a content criterion, not a bank policy check. If the row is absent, preserve the gap and replay a new labeled run, never backfill.',
        refs: [sdk, evaluators, observe]
      },
      {
        title: 'Compare versions without averaging away risk', minutes: 35,
        why: 'An optimizer suggestion is a hypothesis. Compare the same keys and inspect regressions before accepting an improved average.',
        steps: [
          'Predeclare the teaching thresholds: at least 11/12 turns, 5/6 complete conversations and zero critical failures. All current structured fields, retrieval and evidence are mandatory, so these small fixtures effectively require a clean sweep. No threshold here is a regulatory standard.',
          'Run the comparison. Build a paired table of still correct, repaired, newly failed and still failed keys for baseline versus candidate. Compute change in percentage points. Check role, case and access slices; show denominators, especially for revoked.',
          'Write one change request for the retrieval owner. Compare candidate with python -B quality.py corrected. Identify which cache behavior changed and whether any prior passing key regressed. The corrected fixture is a scripted counterfactual, not an optimizer job or a trained model.',
          'Run python -B quality.py refund and python -B -m unittest test_quality.ReleaseTests.test_mandatory_fields. Test a rule that only considers the two numeric thresholds. Explain to a risk owner why the override must be separate.'
        ],
        command: 'python -B quality.py',
        expect: 'Baseline 9/12 HOLD; candidate 11/12 HOLD; corrected 12/12 PASS; missing 11/12 HOLD. Candidate reviewer=5/6, D03=3/4 and revoked=0/1.',
        challenge: 'Would a 90% turn target alone clear the candidate or refund variant? Can the single revoked example estimate the real disclosure rate?',
        gate: 'HOLD any critical regression even when averages rise. PASS refers only to these synthetic fixtures and cannot authorize production use.',
        answer: 'Eight still correct, three repaired agent first turns, one new reviewer failure, zero still failed. Gain: 2/12 or 16.7 percentage points. Both flawed versions clear 90%. Block the revoked cache read before generation; corrected repairs one key with no loss. One negative control detects this defect but cannot estimate prevalence. If totals disagree, count keys once regardless of how many checks failed.',
        refs: [news, observe]
      },
      {
        title: 'Run the regression gate and rehearse rollback', minutes: 25,
        why: 'A rollback target must itself satisfy current policy. Yesterday’s build may no longer be safe, and an unavailable dependency can fail closed while still disrupting service.',
        steps: [
          'Run the tests. Separate a green test suite from an approved candidate: negative tests pass when a flawed version is held. Name the incident lead, retrieval owner and evidence reviewer on your decision record.',
          'Inject python -B quality.py outage. Compare with python -B quality.py corrected. Identify four newly unserved keys, two expected withholds and the first condition that would stop a canary. Record counts, not raw case notes.',
          'Draft the rollback sequence: pause the proposed version, stop stale reuse, route to manual review, check current access and policy on any fallback, replay both roles and obtain independent sign-off. Do not actually switch services. State what happens if baseline is the only fallback.',
          'Deliver a 60-second handoff: version, dataset, defect key, impact, containment, owner, next check and residual unknowns. Choose the optional 180-minute R1 state or R2 service exercise in recovery.md; neither is part of this core clock.'
        ],
        command: 'python -B -m unittest -v test_quality',
        expect: 'Workbench tests report OK. After step 2: outage HOLD turns=8/12 conversations=2/6; corrected PASS turns=12/12 conversations=6/6.',
        challenge: 'A fallback responds quickly but serves only P1, and no verified prior version is available. Can staff declare recovery based on a successful D01 reply?',
        gate: 'HOLD on failed tests, stale policy, missing evidence or any unauthorized retrieval. No verified fallback means manual review, not an automatic downgrade.',
        answer: 'Q1 candidate: HOLD D03-reviewer-2; retrieval owner disables stale reuse in the proposed design. Baseline also fails. Outage loses both D01 roles, D02 reviewer and D03 agent at P2. Other withholds are correct. Require full replay, backlog reconciliation and incident lead review before recommending resumption. Neither a fast reply nor a tabletop proves RTO. If unittest cannot import quality, run from the folder containing cases.json.',
        refs: [observe, sessions]
      }
    ]
  });
})();
