(() => {
  const news = 'https://news.microsoft.com/events/ignite/2026/book-of-news/#:~:text=Microsoft-Decision-1.1%20now%20generally%20available';
  const costs = ['Cost and FinOps overview', 'https://learn.microsoft.com/azure/foundry/concepts/manage-costs'];
  const optimize = ['Cost optimization overview', 'https://learn.microsoft.com/azure/foundry/concepts/optimize-costs'];
  window.tracks.push({
    id: 'economics',
    title: 'Economics | What does one useful dispute summary cost?',
    audience: 'Product owners, platform engineers and FinOps analysts',
    goal: 'Select a model route and capacity plan for Meridian Bank using cost per correct, on-time case. Defend a fallback and name the person responsible for overspend.',
    prereq: 'Python 3.11+ and a terminal in synthetic-workshops. Use cases.json read-only. No account or network. Keep a paper ledger. All rates, timings and capacity limits are invented, not quotes or benchmarks. If results drift, remove flags and run python -B -m unittest test_economics before continuing.',
    ignite: '17 November 2026: Ignite announced Microsoft-Decision-1.1 generally available for structured decisions. Test eligibility for routing only. An announcement does not establish regional access, policy clearance, performance or price. Recheck current Learn guidance and the model catalog before any trial.',
    source: news,
    labs: [
      {
        title: 'Screen a model before comparing prices', minutes: 30, pilot: true,
        why: 'A structured label can select a review queue. It cannot authorize a refund. A cheap model with missing evidence is not a valid alternative.',
        steps: [
          'Read the three notes in cases.json. Draw columns for ID, supported amount, unresolved fact and next human check. Do not add up the two D01 entries.',
          'Propose a closed set of queue labels: settlement, records, reconciliation. Assign each note one label and specify the manual fallback for an invalid label.',
          'Run the command. Compare the first three eligibility lines with eligibility() in economics.py. Record which evidence is missing for Microsoft-Decision-1.1. The standard and small rate cards are fictional and unrelated to that model.',
          'Build a trial card: exact version and region availability, permitted data boundary and policy owner, then matched accuracy, latency and cost evidence. Mark each item unknown unless supplied. No live lookup is required.'
        ],
        command: 'python -B economics.py --scenario baseline',
        expect: 'HOLD: missing region, policy, evaluation. The hypothetical complete packet permits a routing trial only. Transaction approval remains outside scope.',
        challenge: 'Run python -B -c "import economics as e; print(e.eligibility(\'structured-routing\', region=True, policy=True))". Would a region match and policy review suffice?',
        gate: 'HOLD if a check is absent, a label is unsupported or any route can authorize a transaction. Preserve the human review queue.',
        answer: 'D01: USD 42, settlement pending; verify settlement. D02: unknown, obtain record. D03: USD 18, reconcile unconfirmed reversal. The challenge still lacks evaluation. Compare all three labels with the frozen answers before considering a trial; even perfect labels do not confer authority.',
        refs: [['Ignite 2026 | Microsoft-Decision-1.1', news], optimize]
      },
      {
        title: 'Reconcile four attempts to three cases', minutes: 30, pilot: true,
        why: 'A retry consumes time and can consume tokens. Counting attempts as delivered summaries rewards unnecessary work.',
        steps: [
          'Freeze D01 through D03, their required follow-ups and a 2,000 ms inclusive deadline. Copy the attempt rows. Mark the final response for each ID and sum incremental milliseconds including backoff.',
          'For each row calculate fresh input = inputs minus cached. Multiply fresh, cached and output counts by 4, 1 and 12 USD per million respectively. Divide their sum by one million. Do not charge cached tokens twice.',
          'Add $0.000200 for one reused lookup per distinct case. Sum all charges, including failed attempts. Count only final HTTP 200 summaries matching amount and human check within deadline. Divide by that count, not by calls.',
          'Reconcile the printed ledger. Separate model, lookup and total amounts. State what is excluded: hosting, storage, evaluation and human handling. These are not all-in bank costs.'
        ],
        command: 'python -B economics.py --scenario baseline',
        expect: '4 attempts, one 429, 3/3 good. Model $0.012000, total $0.012600, unit $0.004200 PASS.',
        challenge: 'Run python -B economics.py --scenario paid-retry. Replace the zero-token 429 with a failed 503 attempt carrying 400 fresh tokens. Reconcile the difference without adding another case.',
        gate: 'HOLD for a missing case, an unexplained charge or an incorrect final answer. Never assume every failed request has zero billed usage.',
        answer: 'D01 costs (600×4 + 400×1 + 100×12) / 1,000,000 = $0.004000 before lookup. D02 costs $0 + $0.003200 and D03 $0.004800. Add $0.000600. Dividing by four would report $0.003150 incorrectly. Paid retry adds $0.001600: $0.014200 / 3 = $0.004733 rounded.',
        refs: [costs]
      },
      {
        title: 'Compare context, cache and routing on the same cases', minutes: 30, pilot: true,
        why: 'Lower spend is not savings if a shorter answer invents a fact. Change one lever per replay and hold the workload fixed.',
        steps: [
          'Run the full replay. Copy baseline, cold, trim, route and invented into a matrix: total, good, unit, p95 and gate. Ignore the separate capacity worksheet for now.',
          'Inspect fixture(). Cold converts 400 cached tokens per successful call to fresh. Trim removes 200 fresh tokens per successful call. Identify redundant instructions to remove while retaining disputed amounts, uncertainty and human checks.',
          'Route only D02 to the synthetic small rate card (2/1/4 per million). Run python -B economics.py --scenario route. Compare its amount and follow-up to cases.json. Calculate savings against baseline, not cold.',
          'Rank passing candidates by unit cost. Describe how to verify actual cache usage, model support, prefix requirements and possible write charges. These toy hit counts do not predict real cache behavior.'
        ],
        command: 'python -B economics.py',
        expect: 'Cold $0.016200, trim $0.010200 and route $0.011000 total. All three preserve 3/3 good and 1,800 ms p95 in the fixture.',
        challenge: 'Run python -B economics.py --scenario invented. Find the single changed field. Compare cost per good case even though the model bill did not change from route.',
        gate: 'HOLD a cheaper route on any lost fact or missed deadline. Restore the last passing prompt and compare the same IDs again.',
        answer: 'Cold adds 1,200×3 micro-USD. Trim saves 600×4 micro-USD, or 19.05%, and wins at $0.003400 per good case. Route saves 12.70%. Invented converts unknown to zero: D02 fails, $0.011000 / 2 = $0.005500. Do not stack the savings without a combined replay.',
        refs: [optimize]
      },
      {
        title: 'Find the cache break-even point', minutes: 30, pilot: false,
        why: 'A warm demonstration hides the cost of a changing prefix. Estimate what happens when only a fraction of the planned cache hits materialize.',
        steps: [
          'Start from the cold run. Confirm 3,000 input and 300 output tokens across successful attempts. Record the three lookups. Price this mix without any cache discount.',
          'Define h as the fraction of 1,200 eligible input tokens actually served from cache. Compute total at h = 0, 0.5 and 1. Keep the 3-case denominator and assume no extra writes.',
          'Set a target of $0.004800 per good case. Solve for the minimum h. Sketch a stable policy prefix followed by changing case text. Never remove the boundary between policy and case data.',
          'Have a partner verify the midpoint with python -B -c "import economics as e; print(e.replay(e.replace(r, cached=r.cached//2) for r in e.BASE)[\'unit\'])". The result is in micro-USD.'
        ],
        command: 'python -B economics.py --scenario cold',
        expect: 'Cold model $0.015600 plus $0.000600 lookups. Midpoint unit 4800 micro-USD.',
        challenge: 'Assume a hypothetical extra $0.000900 write charge per set at every nonzero hit fraction. Recompute the minimum h. What if zero eligible tokens match?',
        gate: 'HOLD the savings forecast if the hit fraction is unmeasured or required hits exceed available tokens. Budget cold until validated.',
        answer: 'Total = $0.016200 minus $0.003600 × h. At half hits total is $0.014400; at full hits $0.012600. The target requires at least 50% without writes or 75% with that extra charge. With no matching prefix use $0.005400 per case, above target.',
        refs: [optimize]
      },
      {
        title: 'Measure the tail and bound retries', minutes: 30, pilot: true,
        why: 'The employee waits through queueing and retries. A fast final call can conceal a late case, and excluding late cases biases p95.',
        steps: [
          'Run python -B economics.py --scenario baseline. Sum each ID’s incremental durations. Sort case times and take rank ceiling(0.95 × count), counting from one. Include late and failed observations; report missing IDs separately.',
          'Compute HTTP 429 share using attempts, then the share of cases touched by a 429. Keep these denominators distinct. Record the remaining deadline after D02’s first attempt.',
          'Run burst and inspect D02. Compare the new total cost, p95 and useful count. Write a policy allowing at most one retry only when backoff plus expected work fits the remaining deadline. Otherwise return to human handling.',
          'Run python -B economics.py --scenario baseline --deadline 1799 and repeat at 1800. Explain why a one-millisecond change flips the gate. Three fixtures are a regression check, not a service-level estimate.'
        ],
        command: 'python -B economics.py --scenario burst',
        expect: 'Burst: D02 takes 3,000 ms, p95=3000ms, 2/3 good, unit $0.006300 HOLD.',
        challenge: 'Run python -B economics.py --scenario all-late. What value should finance record when the denominator disappears? Do not discard the bill.',
        gate: 'HOLD for any late case, missing evidence or zero good cases. Do not retry indefinitely or report a zero unit cost.',
        answer: 'Baseline sorted times: 900, 1,300, 1,800 ms. Rank 3 selects 1,800. One 429 affects 25% of attempts but 33.33% of cases. D02 has 1,700 ms left; 1,500 fits but 2,700 does not. The inclusive deadline passes at 1,800 only of the two tested limits. All-late retains $0.012600, 0/3 good, unit undefined HOLD.',
        refs: [costs, optimize]
      },
      {
        title: 'Choose PAYG, PTU or Batch under load', minutes: 30, pilot: true,
        why: 'A lower hourly bill can mean less work was served. Compare equal volumes and deadlines before committing spend.',
        steps: [
          'Use the independent baseline worksheet. One set is three new cases with the original attempt mix. For N sets submitted in one hour assume pay-as-you-go (PAYG) can serve all at $0.012 model plus $0.0006 lookup per set. This is not a quota guarantee.',
          'Provisioned throughput units (PTU) cost a fictional $9 per deployed hour even idle and cover 1,200 sets here. Add lookups for served sets and $0.012 per overflow set up to 300. Queue the remainder unpriced. Solve the crossover before overflow.',
          'Compare the printed 0, 100, 750, 1,000, 1,400 and 1,600 rows. Mark incomplete rows. For a separate offline reporting copy only, assume Batch halves model charges, keeps lookup costs and takes 20 hours against a 30-hour deadline. Its 24-hour target is not guaranteed.',
          'Run python -B economics.py --sets 1000 --batch-hours 36. Record the late result and choose a fallback. Volume fit does not prove p95: require a representative peak replay including overflow latency before sizing.'
        ],
        command: 'python -B economics.py',
        expect: 'Idle PTU $9. At 750 sets PAYG and PTU both cost $9.45. At 1,000: PAYG $12.60, PTU $9.60, asynchronous Batch $6.60. At 1,600 PTU queues 100 sets.',
        challenge: 'Run python -B economics.py --sets 1400 --spill 0. Identify unserved cases and explain why the smaller PTU invoice is not a win.',
        gate: 'HOLD incomplete capacity or late Batch. Never assign the two-second interactive lane to Batch. If overflow is not validated, defer to the staffed queue rather than promising instant service.',
        answer: '$9 / $0.012 = 750 sets. Prefer PAYG at 100 and evaluate PTU for steady 1,000. At 1,400 with spill, $9 + $0.84 + $2.40 = $12.24. Without spill, 200 sets or 600 cases wait. At 36 hours Batch misses by six hours; flag the report late and use a validated synchronous path for future time-sensitive work.',
        refs: [optimize, costs]
      },
      {
        title: 'Stress a commitment across a shift', minutes: 30, pilot: false,
        why: 'Two busy windows can hide six idle hours. Distinguish what a fixed commitment costs from the cost of meeting a burst.',
        steps: [
          'Sketch eight consecutive deployed hours: six idle, one with 1,000 sets, one with 1,400. Run the command for the peak and repeat with --sets 0 and --sets 1000. Use hourly rows, not the separate monthly forecast.',
          'Sum PAYG and PTU across the shift. Count base sets and spilled sets separately. Divide base sets by 8 × 1,200 to obtain utilization in this toy model. Do not count spill as provisioned work.',
          'Estimate peak attempt and token demand if all 1,400 sets arrive evenly over ten minutes. Use four attempts, 3,000 metered input and 300 output tokens per set. Explain why the hourly envelope cannot establish short-window throughput.',
          'Design a load-test record with minute, model version, request count, estimated quota tokens, actual billed tokens, 429 count and end-to-end case p95. Leave unobserved service limits blank.'
        ],
        command: 'python -B economics.py --sets 1400',
        expect: 'Peak spill 200 sets, no queue at the hourly level. Shift PAYG $30.24 versus PTU $75.84.',
        challenge: 'Repeat the peak at --sets 1600 --spill 100. Compute backlog and identify a fallback owner. Do not price delayed work as completed.',
        gate: 'HOLD a commitment justified only by the peak hour or an assumed quota. Require a new stress replay with no unowned backlog.',
        answer: 'Six idle hours cost $54. Add $9.60 and $12.24. Base utilization = 2,200 / 9,600 = 22.92%. Ten-minute demand averages 560 attempts and 462,000 metered tokens per minute, not a quota calculation. Stress leaves 300 sets or 900 cases queued. Platform operations must pause intake or transfer work to staffed review.',
        refs: [optimize, costs]
      },
      {
        title: 'Close the FinOps review with a stop rule', minutes: 30, pilot: true,
        why: 'A budget alert is a notification, not enforcement. Give a named team responsibility for the spend, quality threshold and rollback.',
        steps: [
          'Forecast one 1,000-set baseline PAYG window per day for 30 days. Split model and lookup charges. Label the worksheet Disputes / employee summaries / baseline / USD. Compare with the $300 alert threshold.',
          'Run the command. Assign Disputes FinOps to reconcile usage against delayed billing by meter daily, platform operations to pause optional reporting on alert and the product owner to restore the last passing route if accuracy or p95 regresses.',
          'Write a decision record with volume, deadline, denominator, unit cost, coverage, excluded costs and control owner. Distinguish Azure Cost Management budgets (alert, not block) from Foundry cost controls (preview; verify scope and enforcement before relying on them).',
          'Calculate the same monthly PAYG forecast using trim. Run python -B -m unittest test_economics. Retain the test result and all-late HOLD as evidence. If an expected line is missing, check the scenario flag and rerun the default replay.'
        ],
        command: 'python -B economics.py --sets 1000 --budget 300',
        expect: 'PAYG forecast $378.000000 vs $300 ALERT, not a block. The worksheet always uses baseline even if another case scenario is selected.',
        challenge: 'Run python -B economics.py --sets 1000 --budget 400. Does clearing the alert change the cost or make the invented route acceptable? Consider whether an always-on PTU fits a one-hour daily workload.',
        gate: 'HOLD a spend recommendation if evidence, ownership or rollback is missing, if the forecast exceeds plan without review, or if any correctness or latency check fails. A lab PASS never authorizes deployment.',
        answer: '$360 model + $18 lookup = $378, $78 over plan for 90,000 assumed good cases. Trim projects $306, still $6 over. A $400 threshold clears the alert only; invented still fails. Always-on PTU would cost $9 × 24 × 30 + $18 = $6,498. Keep PAYG as the intermittent reference, pause optional work and seek budget review; do not silently relax quality.',
        refs: [costs, optimize]
      }
    ]
  });
})();
