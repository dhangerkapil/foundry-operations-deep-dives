# Source register and SDK translation lab

Checked 22 December 2026. Public references only. Dates below describe the announcement or review, not perpetual eligibility. The 16 distinct destination pages used in lab references returned HTTP 200 during preparation; reachability alone does not certify every feature. Recheck current region, SKU, provider, preview and permission constraints before an optional PoC.

## Ignite 2026 · Book of News, 17 November

Public announcement texts reviewed from the Ignite archive; links to original sections. These are changes to investigate, not capabilities exercised by Python.

- [Microsoft-Decision-1.1](https://news.microsoft.com/events/ignite/2026/book-of-news/#:~:text=Microsoft-Decision-1.1%20now%20generally%20available): structured decisions. E tests eligibility for routing, not autonomous banking decisions or measured price.
- [Agent 365 and tools](https://news.microsoft.com/events/ignite/2026/book-of-news/#:~:text=Microsoft%20Agent%20365%20expands%20governance%20for%20agents%20and%20their%20tools): identify ownerless agents. S asks who owns the route; inventory is not an authorization decision.
- [Continuous improvement](https://news.microsoft.com/events/ignite/2026/book-of-news/#:~:text=Turning%20production%20experience%20into%20better%20agents): multi-turn evaluation, production insights, optimizer and preview human annotation. Q uses a paired replay and independent labels. If a prompt change fails, isolate retrieval and access before considering the announced Managed or Programmed Training previews. Never tune on the release holdout.
- [Windows local and hybrid](https://news.microsoft.com/events/ignite/2026/book-of-news/#:~:text=Windows%20expands%20local%20and%20hybrid%20capabilities): appropriately sized Windows 365 Cloud PCs can run compatible local models. L rejects confusing a Cloud PC with the physical branch laptop. This is not an Azure Local availability announcement.

## Technical checks · Microsoft Learn

- [Optimization](https://learn.microsoft.com/azure/foundry/concepts/optimize-costs), [billing](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [FinOps](https://learn.microsoft.com/azure/foundry/concepts/manage-costs): compare token consumption and idle provisioned capacity; separate budget alerts from preview controls. Batch targets are not deadlines. All prices and demand curves here are invented.
- [Connected model constraints](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/ai-gateway): BYOM connected prompt agents exclude native guardrails and IQ knowledge bases in the reviewed configuration. [RBAC guidance](https://learn.microsoft.com/en-us/azure/role-based-access-control/best-practices) and [Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/overview) inform the review; the policy matrix itself is fictional.
- [Evaluation](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-overview), [built-in evaluators](https://learn.microsoft.com/en-us/azure/foundry/concepts/built-in-evaluators), [observability](https://learn.microsoft.com/en-us/azure/foundry/concepts/observability): compare outputs, turns, conversations and trace evidence. The local judge is illustrative, not a built-in evaluator. [IQ permissions](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/foundry-iq-connect): verify the per-user authorization context before accepting retrieval; never assume missing user context filters results.
- [Device CLI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-foundry-local-cli): first downloads need connectivity. [Azure Local](https://learn.microsoft.com/en-us/azure/azure-sovereign-clouds/private/foundry-local/overview) and [disconnected preparation](https://learn.microsoft.com/en-us/azure/azure-sovereign-clouds/private/foundry-local/disconnected-operations/how-to-prepare): separate infrastructure, Arc cluster and staged dependencies. The L lessons link operational guidance; no hardware test or residency attestation was performed.

## Optional paired code-reading exercise · no SDK installation

1. Reproduce `python -B quality.py candidate`. Record one turn key, its session, version, policy and response identifier. A `sim-` ID is never a cloud response ID.
2. In the [Azure AI Projects sample directory](https://github.com/Azure/azure-sdk-for-python/tree/main/sdk/ai/azure-ai-projects/samples) locate [response evaluation](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ai/azure-ai-projects/samples/evaluations/sample_agent_response_evaluation.py). On paper separate the evaluation definition (`evals.create`, responses scenario, testing criteria) from its execution (`evals.runs.create`, evaluation ID and source). Map the row’s `resp_id` to `response_id` as in the sample. Its `builtin.violence` criterion does not establish correct amounts, identity, entitlement, citations or a safe release. Mark each as a separate required check. Do not execute the sample or upload the fixtures.
3. Read the [Agent Framework Invocations 01-basic](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/invocations/01-basic) pattern: the handler maintains its own in-memory history by `agent_session_id`; JSON and streaming are transport choices, not durable history. Contrast `python -B quality.py restart` and `python -B quality.py corrected`. Explain why an old session ID cannot establish current access. Capture a fresh authorization decision for every turn and reject unbound state.
4. Exchange records. Partner must identify which fields are local correlation keys vs service IDs, distinguish retrieved vs cited sources, and explain why a single response score cannot recover multi-turn state. Hold if any link is missing.

[Immersion hub](https://dhangerkapil.github.io/agentic-ai-immersion/) and [readiness lesson](https://dhangerkapil.github.io/agentic-ai-immersion/docs/workshop-guide/foundations/t0-01) informed navigation and teaching sequence. No site or SDK assets were copied.

[Portal evaluation steps](https://learn.microsoft.com/en-us/azure/foundry/how-to/evaluate-generative-ai-app) checked 22 December 2026: individual-turn mappings, dataset target, project permissions and judge prerequisites support the optional Q+ walkthrough. The portal guide marks full conversations preview; the broader Ignite announcement does not override interface-specific qualifications. Book of News uses text fragments; search by heading where the browser lacks support.

## Evaluation engineering · additional source map

- [Choose custom evaluators](https://learn.microsoft.com/azure/foundry/concepts/evaluation-evaluators/custom-evaluators) and [rubric lifecycle](https://learn.microsoft.com/azure/foundry/concepts/evaluation-evaluators/rubric-evaluators): use a prompt judge for a focused semantic question; use a versioned rubric for separate dimensions. Neither replaces permission enforcement. Notebook 29 uses direct model output, not the catalog.
- [Quality rubrics](https://learn.microsoft.com/azure/foundry/concepts/evaluation-evaluators/quality-rubric-evaluators): 39 and 44 use the published normalization and request shape. Lab 23 uses a different human scale. Recording the request does not verify the service.
- [Other custom evaluators](https://learn.microsoft.com/azure/foundry/concepts/evaluation-evaluators/other-custom-evaluators): 40 exercises the preview code grader locally. Turn-level only; keep conversation checks separate. External lookups call for a different design such as an endpoint evaluator.
- [Safety rubrics (preview)](https://learn.microsoft.com/azure/foundry/concepts/evaluation-evaluators/safety-rubric-evaluators): 41 separates forbidden disclosures from failure to assist. [Task-level rubrics (preview)](https://learn.microsoft.com/azure/foundry/concepts/evaluation-evaluators/task-level-rubric-evaluator): 42 requires complete annotations as a stricter local rule.
- [SDK evaluation samples](https://github.com/Azure/azure-sdk-for-python/tree/main/sdk/ai/azure-ai-projects/samples/evaluations) are further reading, not included dependencies. Recheck supported regions, versions, preview conditions, authorization and billing before a separate service trial.

## Research to practice

See the [item-level source map](NAVIGATOR.md). The browser review and notebook extensions apply the following concepts to independently invented numbers. They do not implement a portal or provide licensing advice.

- [Plan consumption](https://learn.microsoft.com/en-us/training/modules/understand-economics-usage-based-ai/5-ways-to-pay): compare demand uncertainty with commitment risk. The block in notebook 10 is an invented contract.
- [Control spending](https://learn.microsoft.com/en-us/training/modules/control-usage-based-ai-consumption-spending/3-set-limits-alerts): distinguish alerts, per-user limits and policy-level limits from an application reservation.
- [Select a reporting source](https://learn.microsoft.com/en-us/training/modules/optimize-business-value-usage-based-ai/2-find-data-question): reconcile time, scope and finality before declaring a discrepancy.
- [Evaluate value](https://learn.microsoft.com/en-us/training/modules/optimize-business-value-usage-based-ai/3-connect-credits-value): cash and staff capacity need separate evidence.
- [Forecast and oversee](https://learn.microsoft.com/en-us/training/modules/analyze-ai-spend-value-agent-365-business-analytics/5-forecast-spend-oversee-budget): notebook 34 uses a simple linear projection plus a closing event, **not** the service forecast algorithm.

## Further learning · usage and value

[AI Skills Navigator](https://aiskillsnavigator.microsoft.com/en-us) and Microsoft’s [Tokenomics and FinOps Concepts playlist](https://aiskillsnavigator.microsoft.com/en-us/playlists/precreated/precreatedplaylist-ff0ee36feb59e98babf17c9e9df8217c77d92340c1b31557311bbdb51cbe28b4) cover planning, consumption controls, role-specific cost management and agent governance. The desk exercise uses original synthetic assumptions, not published prices. Copilot, Copilot Studio and Foundry are distinct billing contexts.
