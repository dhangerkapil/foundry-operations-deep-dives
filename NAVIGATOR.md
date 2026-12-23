# AI Skills Navigator crosswalk · Tokenomics and FinOps Concepts

Checked 23 December 2026 against public pages only. This is an original study map, not a copy or summary of Microsoft training. It tells a facilitator which Navigator item to pair with which lesson here, where the two disagree in scope, and which product boundary to keep in view. Recheck every link, role name, refresh interval and availability statement before a delivery; Microsoft updates these pages often.

## How this was checked

- **Navigator home** (`https://aiskillsnavigator.microsoft.com/en-us`) is a client-rendered app; a plain request returns an empty shell. Its build configuration lists the Tokenomics playlist as the first featured item on the home page, followed by a Copilot Studio lab and a GitHub Copilot badge playlist. In a separate rendered-browser check on the same day, the lead reviewer saw role filters and the featured playlist on the home page; that check, not this author, is the source for the rendered-UI notes below.
- **Playlist** ([Tokenomics and FinOps Concepts](https://aiskillsnavigator.microsoft.com/en-us/playlists/precreated/precreatedplaylist-ff0ee36feb59e98babf17c9e9df8217c77d92340c1b31557311bbdb51cbe28b4)): the item list, item types and destination links were read from the public, unauthenticated catalog responses the page itself loads. Catalog metadata: 13 items in 3 sections, last updated 9 December 2026, products Copilot Studio, Microsoft Copilot and Agent 365.
- **Rendered playlist page** (lead reviewer's browser check, anonymous session): the header shows 7 hr 30 min and 13 items, but only 12 item cards appear (item 8 has no card). Selecting the first video sent the anonymous session to a sign-in page, so playback inside Navigator needs an account. No sign-in was attempted.
- **Destinations**: every Learn module returned HTTP 200 on 23 December 2026 and its unit outline was read. Key units were read in full for the cautions below. Both YouTube links resolve to public videos whose titles match the catalog (oEmbed title check only). No account, tenant, purchase, cloud resource or private data was used.
- **Durations**: the per-item catalog figures add to 450 minutes across the 12 available items, which is the 7 hr 30 min the rendered header shows (the page sums the resolved items). The playlist-level catalog record stores a different value, 299 minutes, that the page does not display. Plan with the per-item figures.

## Item by item

Status key: **Verified** = Learn destination returned HTTP 200 and its unit outline was read. **Title match** = public video destination resolves and its title matches the catalog; content was not reviewed, and playback through Navigator needs sign-in. **Hosted** = only on Navigator; no public Learn URL. **Unavailable** = the playlist lists it but its catalog record returns 404.

### Section 1 · Understand and optimize FinOps

| # | Item (type, catalog minutes) | Verified source | Status | Pair with here | Gap or difference |
|---|---|---|---|---|---|
| 1 | AI FinOps as a shared responsibility (video, 2) | [YouTube](https://www.youtube.com/watch?v=3dJZSwcRtoo) | Title match | [FinOps lab](index.html#finops) step 3, E08 stop rule | Short role framing only; our labs add named owners and a stop rule. |
| 2 | Understand and plan the economics of usage-based AI (module, 33) | [Learn](https://learn.microsoft.com/training/modules/understand-economics-usage-based-ai/) | Verified | [Monthly review](index.html#portfolio), FinOps lab step 1, E01, notebook 10 | About **Copilot Credits** (a pooled, tenant-level consumption unit, not currency) and the Copilot Credit Estimator. No token arithmetic. Our E01 screens model eligibility; E02–E03 price attempts and compare cost per correct, on-time case. Tokens per accepted case is the extra calculation in the Quality exercise below. |
| 3 | Control usage-based AI consumption and spending (module, 44) | [Learn](https://learn.microsoft.com/training/modules/control-usage-based-ai-consumption-spending/) | Verified | [Monthly review](index.html#portfolio), E08, notebook 10 budget canary | Spending policies, limits, alerts, credit requests and admin roles in Microsoft 365. Our stop rule is an Azure-side, fictional control; do not present it as a Microsoft 365 spending policy. |
| 4 | Optimize business value of usage-based AI (module, 34) | [Learn](https://learn.microsoft.com/training/modules/optimize-business-value-usage-based-ai/) | Verified | FinOps lab step 2, E03 | Maturity-based allocation and decide/optimize/continue/scale. We add a quality floor: a cheaper route that fails accepted work is not optimization. |

### Section 2 · Manage FinOps by role

| # | Item | Verified source | Status | Pair with here | Gap or difference |
|---|---|---|---|---|---|
| 5 | Use Copilot wisely: balancing usage, cost, and value (module, 11) | [Learn](https://learn.microsoft.com/training/modules/balance-cost-usage-value-copilot/) | Verified | E03 context and routing | End-user habits in Copilot (context, capability, model choice). Not a Foundry deployment decision. |
| 6 | Manage Copilot costs as an administrator (module, 63) | [Learn](https://learn.microsoft.com/training/modules/manage-copilot-costs/) | Verified | E02 attempt ledger, notebook 06, E08 | **Closest match.** Its reconciliation unit separates Copilot credit charges from Foundry charges in Azure. That boundary is the main bridge into this kit. Its billing configuration exercise targets a real tenant; keep it outside this kit. |
| 7 | Manage usage and cost for agents in Microsoft Copilot Studio (module, 29) | [Learn](https://learn.microsoft.com/training/modules/manage-usage-cost-agents-copilot-studio/) | Verified | [Monthly review](index.html#portfolio), E05 retries, E07 commitment, notebook 27 | Separate authoring, preview and evaluation from production. The exercise uses fictional planning units, not actual harness billing rates. |

### Section 3 · Observe, govern, and optimize agents

| # | Item | Verified source | Status | Pair with here | Gap or difference |
|---|---|---|---|---|---|
| 8 | How Microsoft Agent 365 works (video) | none: catalog returns 404 | **Unavailable** | S07 | Do not cite or summarize. A same-title search of the public catalog found no replacement. If a substitute is needed, label it as one, e.g. the [Explore Microsoft Agent 365](https://learn.microsoft.com/training/paths/agent-365-solutions/) path. |
| 9 | Govern agents using Microsoft Agent 365 (module, 94) | [Learn](https://learn.microsoft.com/training/modules/agent-365-govern/) | Verified | S07, S01, notebooks 11 and 14 | Owners, policy templates, access packages, blocking and audit logs, with tenant exercises. Our S07 is a paper inventory; it adds the rule that inventory is not authorization. |
| 10 | Manage AI Agents with Agent 365 (video, 6) | [YouTube](https://www.youtube.com/watch?v=ddlcdU6HdX8) | Title match | S07 | Orientation only. |
| 11 | Monitor and manage agents with Microsoft Agent 365 (module, 71) | [Learn](https://learn.microsoft.com/training/modules/agent-365-monitor-manage/) | Verified | S07, notebook 15 audit replay, Q05 | Agent ID, registry, map, exceptions and effectiveness. Registry visibility is a governance signal, not quality evidence; pair with Q05 traces. |
| 12 | Unlock governance for your AI workforce with Microsoft Agent 365 (skilling session, 25) | Navigator player only | **Hosted** | S07 | No public Learn URL; streamed inside Navigator. Playback without sign-in not tested. Treat as optional viewing. |
| 13 | Analyze AI spend and value with Agent 365 Business Analytics (module, 38) | [Learn](https://learn.microsoft.com/training/modules/analyze-ai-spend-value-agent-365-business-analytics/) | Verified | FinOps lab step 3, E08 | Leader-facing spend, forecast, budget oversight and delegation. The product is linked as a preview on the [Agent 365 overview](https://learn.microsoft.com/en-us/microsoft-agent-365/overview). |

## Product boundaries to keep separate

| Context | Unit of consumption | Where it is controlled and seen | What this kit models |
|---|---|---|---|
| Microsoft 365 Copilot and Copilot Credits | Credits from one tenant-level pool; some experiences are included in the per-user license | Microsoft 365 admin center cost management and spending policies | Monthly review: seats and pooled demand; notebook 06: attribution |
| Copilot Studio agents | Credits; metering depends on the harness, and one harness also meters build time | Copilot Studio and Power Platform admin, plus the Microsoft 365 pool | Notebook 27: evaluation capacity, not a harness emulator |
| Microsoft Foundry | Azure consumption by subscription, resource, deployment and model meter | Azure Cost Management, budgets and invoices. The Foundry cost pages read the same billing data; current-month figures stay provisional until the period closes, and preview cost-control totals are calculated separately as near-real-time estimates | E01–E08, FinOps lab, notebooks 06–10, all fictional prices |
| Agent 365 | Per-user licence; inventory, governance and Business Analytics views | Microsoft 365 admin center (registry, map, policies) | S07 and notebook 11 for ownership; 34 for spending concentration |

## Technical cautions

1. **Credits are not tokens or currency.** Learn gives a reference pay-as-you-go rate for Copilot Credits but warns that agreements, discounts, currency and taxes change the price actually paid. Never convert this kit's synthetic token prices into credits.
2. **Two systems, one cost question.** [Manage Copilot costs, unit 5](https://learn.microsoft.com/en-us/training/modules/manage-copilot-costs/5-reconcile-copilot-agent-costs) separates credit charges from Foundry Azure charges. It warns that the same tagged pay-as-you-go charge can appear in both views and must be booked once. Keep credits, tokens and currency in separate columns.
3. **Monitor fresh, close on settled.** The same unit gives different refresh and lag behaviour per signal (policy edits, consumption views, billed amounts, Azure finalization). Watch current usage daily as a directional signal for spikes; book figures for financial close only once the period is closed and invoiced. A changed setting is not evidence of a billing effect until a later refresh shows it. This matches our E08 rule about reconciling against delayed billing.
4. **Controls differ in what they stop.** A Microsoft 365 spending policy can have no limit at all. Where a cap applies (item 3 uses Cowork as its example), reaching it blocks *new* tasks until the period resets or more capacity is granted, while a task already running can finish. The Classic Copilot Chat billing budget in item 6 only sends an alert, and usage continues. An Azure budget likewise only notifies after periodic evaluation and does not stop resources ([Foundry cost management](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)). Our notebook 10 "spending stop" is a fictional application control, not any of these products.
5. **Licensed users are not always free.** In Copilot Studio the licensed-employee (B2E) exemption applies only to some harnesses and channels. The Microsoft Copilot harness (for reasoning-heavy, multistep agents) meters during authoring and preview too, and that exemption never applies to it. Rates change; Learn points to [Copilot Studio billing rates](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management) for current values.
6. **Attribution has limits.** Learn notes that Foundry project-tag attribution covers supported models sold by Azure, not Marketplace models. Azure [cost allocation](https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/allocate-costs) changes showback, not the invoice. Our allocation splits are teaching assumptions.
7. **Efficiency is not ROI.** Tokens per accepted outcome is an indicator; ROI needs a finance-approved formula. The kit's capacity value is explicitly not cash savings.
8. **Inventory is not authorization.** Agent 365 registry, ownership and risk views help governance teams find work. Per-request access must still be decided independently (S07, notebook 12).

## What the extended kit covers

Start with [token economics](index.html#finops), then [compare monthly budgets](index.html#portfolio). The credit pool and funding block are fictional; no conversion to real Copilot Credits, model tokens or invoice rates is implied. Run 06 to reconcile charge evidence, 07 to test context versus rework, 10 to reserve headroom and 11 to check accountability. In 19 compare standby and late work; in 27 preserve the evaluation population under budget pressure; in 30 distinguish cash and time returned; in 34 quantify concentration and a closing shock.

### Where to continue on Microsoft Learn

- Use items 2, 3, 6 and 7 for actual policy precedence, purchase terms and current metering rules. Before changing a policy, check the product, harness, billing scope, eligible users and who can approve additional capacity. The monthly exercise does not configure a tenant.
- Items 9 and 11 include admin activities. Use only authorized training environments. The workshop uses independent evidence rather than live Agent 365 controls. Notebook 34 does not reproduce Business Analytics forecasts.
- The Navigator playlist does not measure device or Azure Local costs. Notebook 19 extends its cost-per-outcome method with local staffing and recovery assumptions, not hardware benchmarks.

## Transferable exercises · offline, synthetic, 15–20 minutes each

All values are invented. Run on paper or alongside the named command; no tenant, purchase or cloud call.

| Track | Exercise | Pair with | Pass when |
|---|---|---|---|
| **Economics** | *Two-ledger close* (statements below). Build three columns (credits, tokens, USD), match rows across the two statements by billing reference, book each matched pair once, and state which total is final on the statement date. | Item 6, E02, E08 | No unit is converted without the printed rate; matched pairs count once; the Foundry meter still counts; unsettled rows are marked provisional; totals match the key. |
| **Security** | *Owner versus access.* Five inventory rows: one ownerless, one blocked, one listed without an assignment, one unlisted with an assignment, one active. For each, decide registry action and per-request access separately. | Items 9 and 11, S07, `python -B security.py ownerless` | Listing never grants access; ownerless and blocked rows HOLD; the two decisions are recorded separately. |
| **Quality** | *Cheaper is not better.* Run `python -B economics.py` and `python -B economics.py --scenario invented`. From the attempt rows, add input and output tokens for each (both total 3,300 over four attempts). Compute tokens and cost per accepted case, explain how a lower bill can sit beside a worse unit figure, and write a scale/optimize/stop recommendation. | Items 4 and 13, Q06, E03 | Baseline: 3/3 accepted, $0.012600 total, 1,100 tokens and $0.0042 per accepted case. Invented: 2/3, $0.011000, 1,650 tokens and $0.0055 per accepted case. The learner holds the invented route because it loses a correct case; the lower bill does not offset that. |
| **Local** | *What leaves the bill.* A branch moves a workload to a local device. List which fictional cloud meters disappear and which costs appear (hardware, staging, operator time, update windows). Decide what a FinOps owner can still see. | L01, L06 | Learner names at least two costs not visible in any cloud cost view, and does not claim zero cost. |

### Two-ledger close: synthetic statements

Fictional billing period: December. Statement date: 6 January. Fictional PAYG rate printed on the Microsoft 365 statement: $0.01 per credit. Both departments' Copilot pay-as-you-go charges are billed to the same Azure subscription.

*Microsoft 365 Copilot cost statement*

| Row | Department tag | Credits | USD | Billing ref | Status |
|---|---|---|---|---|---|
| M1 | dept-a | 4,000 | 40.00 | AZ-7781 | Billed |
| M2 | dept-b | 2,500 | 25.00 | AZ-7782 | Billed |

*Azure cost statement (same period)*

| Row | Meter | Department tag | Tokens | USD | Billing ref | Status |
|---|---|---|---|---|---|---|
| A1 | Copilot credits PAYG | dept-a | n/a | 40.00 | AZ-7781 | Final |
| A2 | Copilot credits PAYG | dept-b | n/a | 25.00 | AZ-7782 | Estimated (late-December usage not finalized) |
| A3 | Foundry model meter | dept-a | 3,300,000 | 12.60 | AZ-7790 | Final |

**Key.** M1/A1 and M2/A2 are two views of the same charges: book each pair once. A3 is a separate Foundry charge with no Microsoft 365 counterpart, so it still counts. Credits 6,500; tokens 3,300,000; deduplicated total $77.60, of which $52.60 (A1, A3) is final and $25.00 (A2) stays provisional until Azure finalizes it. Adding both statements naively gives $142.60.

## Maintenance

Before each delivery: reopen the playlist and confirm the 13 entries and item 8's status, recheck the Learn links above, and replace any changed role, refresh or licensing statement. Keep this page as links plus original guidance; do not paste module text, screenshots or quiz content.
