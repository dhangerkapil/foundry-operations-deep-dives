(() => {
  const ignite = 'https://news.microsoft.com/events/ignite/2026/book-of-news/#:~:text=Windows%20expands%20local%20and%20hybrid%20capabilities';
  const cli = ['Foundry Local CLI reference (preview)', 'https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli'];
  const site = 'https://learn.microsoft.com/en-us/azure/azure-sovereign-clouds/private/foundry-local/';
  const requirements = ['Requirements for Foundry Local on Azure Local', site + 'concept-requirements'];
  const disconnected = ['Disconnected environments overview', site + 'disconnected-operations/concept-overview'];

  window.tracks.push({
    id: 'local',
    title: 'Foundry Local: one laptop or a shared branch?',
    audience: 'Branch operations, endpoint engineers, platform owners and risk reviewers',
    goal: 'Choose where Meridian Bank can trial a dispute summarizer. Demonstrate when a prepared device, connected site or disconnected site must stop and hand off to a person.',
    prereq: 'Core: Python 3.11+ and the supplied files. Work in the synthetic-workshops folder. No account, network, model, cluster or special hardware required. Use only cases.json. Optional live checks are separate, untested and outside the 180 minutes.',
    ignite: '17 November 2026 · Ignite announced compatible local models through Foundry Local on appropriately sized Windows 365 Cloud PCs. Test the physical-device rule in L01. An announcement does not establish availability, support for a particular size or permission to process bank data. Recheck current Learn requirements and tenant eligibility before any trial.',
    source: ignite,
    labs: [
      {
        title: 'Draw the boundary before choosing the host',
        minutes: 15,
        why: 'A model running next to an application can still run outside the laptop in front of the employee. Meridian permits D01 only on that physical laptop for this exercise.',
        steps: [
          'Read D01 in cases.json. Write one sentence for the reviewer: retain the disputed amount and distinguish posted from pending. Cross out any instruction to refund or label a confirmed duplicate.',
          'Draw two boxes: physical laptop and remote Cloud PC. Put screen, process, model cache, prompt and diagnostics in their actual locations for each option. Mark every crossing, including the remote session.',
          'Run the replay. Compare online with cloud-pc, not prepared: both are online, use D01, assume compatible hardware and have one slot. Underline the one host change and record the blocker.',
          'Keep two columns in your worksheet: simulated placement and permission to release. If Python cannot locate the file, open the terminal in the folder containing local.py and cases.json. Without Python, predict the rows on paper and mark execution unverified.'
        ],
        command: 'python -B local.py',
        expect: 'online: FEASIBLE (simulation). cloud-pc: HOLD: outside physical-device boundary. The header says timing=unmeasured and release=HOLD.',
        challenge: 'The Windows 365 administrator doubles the Cloud PC memory. Does the Ignite announcement plus extra capacity remove the reason for HOLD? What changes if the laptop loses internet access?',
        gate: 'HOLD any host outside the specified boundary, even if fast and fully cached. An unclear policy goes to the data owner, not to a fallback model.',
        answer: 'No. The Cloud PC hosts the process remotely. Increasing memory does not move it. The prepared laptop stays eligible offline under the assumed controls. D01 is USD 42 disputed, not USD 84; verify settlement of the pending item.',
        refs: [['Ignite 2026 · Windows expands local and hybrid capabilities', ignite], cli]
      },
      {
        title: 'Rehearse loss of connectivity on a device',
        minutes: 40,
        why: 'Installing a CLI is not enough. A first run can need both an execution provider for the hardware and the correct model variant. Losing either before the shift can strand the operator.',
        steps: [
          'Core replay: make a preflight card with device class, free memory and disk, driver, execution provider, exact model ID, license, cache, loopback-only service, approved logs, rollback owner and human reviewer. Mark every value assumed, verified or missing. No machine is inspected by local.py.',
          'Compare prepared with cold. To isolate cache from case content, run python -B local.py prepared --omit cache. Now remove provider instead. Record each missing item and the earliest point it could be corrected without moving prompts.',
          'Write a D02 handoff using only the note. Pair-review it against the check field. Mark a guessed amount, including zero, as a failure. If staging fails, use the manual dispute process and ask the endpoint owner to restage before another offline shift.',
          'Optional device exercise only · untested, outside core. Obtain permission for downloads, licensing and an isolated offline test. Use a dedicated supported test laptop with the preview CLI already installed and an approved local service. Check foundry --version and foundry server status. Stop if the endpoint is not loopback or the host is shared.',
          'Optional · while online, run foundry model list --verbose (first use can download providers). Choose a permitted chat variant that fits the device. Replace MODEL_ID throughout with its exact ID. Inspect foundry model info MODEL_ID, run foundry model download MODEL_ID, then foundry cache list. Confirm the ID. Warm up with foundry chat MODEL_ID using only a synthetic note, exit and run foundry model unload MODEL_ID.',
          'Optional · in the approved offline test environment, start a fresh foundry chat MODEL_ID. Ask: Summarize this dispute in one sentence; preserve uncertainty, request a human check and take no action. Append D02 from cases.json. Compare with the handoff. A download request or missing provider means stop, not cloud routing. Exit, unload the test model, restore connectivity per lab policy and have the owner remove only new lab assets and logs per retention rules. Never clear a shared cache.'
        ],
        command: 'python -B local.py',
        expect: 'prepared: offline 1/1 FEASIBLE (simulation). cold: offline HOLD: cache. D02 disputed=unknown. A live answer is not generated by this replay.',
        challenge: 'Run python -B local.py prepared --omit provider --omit cache. Then restore only cache by dropping --omit cache. Which evidence is still missing?',
        gate: 'HOLD until both artifacts, device fit, approved data handling and a reviewer are evidenced. Any invented amount blocks use of the summary even when the placement is feasible.',
        answer: 'The first run lists cache and provider. The second still lacks provider. Stage both online before isolation and retest from an unloaded state. D02: ticket charge disputed, amount unknown; obtain the transaction record. Without device access, keep the paper card and report no live result.',
        refs: [cli]
      },
      {
        title: 'Prepare a shared Azure Local site in two modes',
        minutes: 45,
        why: 'Three branch employees need one shared inference service. An internet outage on a connected deployment is not a conversion to Azure Local Disconnected Operations.',
        steps: [
          'Core tabletop: give one person the platform role and one the reviewer role. Draw branch client, LAN, TLS gateway, model service, local artifact store, identity provider and management plane. Label inference traffic separately from updates and monitoring. Use D03 for both designs.',
          'Connected column: run python -B local.py connected. Request evidence of an Azure Arc-enabled Kubernetes cluster on Azure Local, healthy Foundry Local extension, approved model and runtime, worker headroom, storage, LAN routing, trusted certificates, scoped inference access, session isolation and approved management egress. Assign each check to the platform or network owner.',
          'Disconnected column: run python -B local.py disconnected. Require an existing supported Azure Local Disconnected Operations environment and AKS Arc cluster. Before the isolated exercise, an authorized operator must obtain the extension expansion pack on a connected staging system, verify provenance and version, transfer by the approved route and import locally. Record the import receipt, not just a download record.',
          'Check the local edgeartifacts registry for the selected model and runtime images. The model-pack flag means assets verified in the base pack or an additional imported model pack. Verify local identity, certificate trust and renewal, internal DNS, local monitoring and a tested rollback version. Nothing in the replay imports or provisions anything.',
          'Compare unstaged to disconnected. Remove management-egress from connected with python -B local.py connected --omit management-egress. Treat the loss as a readiness failure under this bank policy, not a prediction that existing inference immediately stops.',
          'Optional site exercise only · untested, outside core. With explicit permission, use the operator’s existing healthy test endpoint and authorized inference client for each available mode. Verify the endpoint, model revision, certificate chain and identity with the operator. Use only the inference portion of the linked guide, never its deployment steps. Submit the L02 prompt with D03 in a new session. Compare the answer and local request status with the reviewer. Close the session, clear test history per policy and leave shared services unchanged. If either mode is unavailable, mark it untested and use the tabletop.'
        ],
        command: 'python -B local.py unstaged',
        expect: 'connected and disconnected each show 3/3 FEASIBLE (simulation) with different evidence. unstaged: HOLD: extension-pack.',
        challenge: 'Run python -B local.py disconnected --omit model-pack --omit local-trust. Could an imported extension alone or a connected-site approval replace those checks?',
        gate: 'HOLD for any missing pack, model, trust, access or required network evidence. If the cluster is unavailable, do not substitute a laptop result or switch to an external endpoint.',
        answer: 'No. HOLD: local-trust, model-pack. The platform owner verifies the local catalog and runtime; the identity owner verifies local sign-in and certificate renewal. D03 disputes USD 18; a reversal was claimed but not confirmed. A human must reconcile the ledger.',
        refs: [requirements, disconnected, ['Prepare a disconnected deployment', site + 'disconnected-operations/how-to-prepare'], ['Connected inference quickstart', site + 'deploy-run-first-model'], ['Disconnected inference quickstart', site + 'disconnected-operations/how-to-deploy-first-model']]
      },
      {
        title: 'Follow the prompt, logs and delayed exports',
        minutes: 30,
        why: 'Local inference describes one processing step. A support bundle, synchronized transcript or delayed export can still cross a prohibited boundary.',
        steps: [
          'Make a ledger with columns for artifact, originating process, destination, reader, retention, deletion owner and evidence. Enter the D01 prompt, response, cache, application history, diagnostics and backup separately. Do not copy prompts into operational logs.',
          'Compare prepared and unreviewed. For each row mark whether physical-device policy permits it. Repeat for a site-only rule using python -B local.py connected --omit residency. Distinguish reviewed management traffic from permission to export case content.',
          'Simulate a queued diagnostics upload on reconnection. Ask who can show the payload fields, destination restrictions, retention schedule and a redacted verification record. Use case ID and decision reason only in the exercise record.',
          'For disconnected operations, separate the documented absence of Microsoft telemetry transmission from the behavior of the surrounding application and manual support exports. If no configuration evidence exists, mark unknown rather than disabled.'
        ],
        command: 'python -B local.py unreviewed',
        expect: 'unreviewed is offline but shows HOLD: telemetry. The connected counterfactual shows HOLD: residency.',
        challenge: 'Run python -B local.py disconnected --omit telemetry --omit residency. The team promises the LAN is isolated. Which ledger fields still need verification?',
        gate: 'HOLD when a destination, reader, retained field, deletion policy or later export is unverified. Never treat offline status as evidence of compliance.',
        answer: 'HOLD: residency, telemetry. Trace local logs, retention, backup and removable support bundles through deletion. Require the privacy owner to approve destinations and the operator to demonstrate controls before repeating the check.',
        refs: [disconnected, cli]
      },
      {
        title: 'Rehearse a fourth user and an absent operator',
        minutes: 30,
        why: 'A branch may have enough slots on paper but still lack the people or controls to handle a surge. Slot counts here are invented planning limits, not measured throughput.',
        steps: [
          'Lay out three numbered session cards and assign D01, D02 and D03 separately. Have a reviewer check that each card retains only its own facts and follow-up. The replay models aggregate demand using D03 as the representative request; it does not run concurrent clients.',
          'Compare connected with burst. At four arrivals and three assumed slots, circle the unserved request. Specify who tells the fourth employee to use the manual queue. Do not silently send the case elsewhere.',
          'Run python -B local.py burst --demand 3 and then python -B local.py burst --demand 3 --omit operator. Name a primary and backup for alerts, certificate renewal, model patching and restoration. Describe how to stop intake and restore the last approved revision.',
          'Design a later authorized load test: freeze model, hardware and prompt set; separate first load from warm responses; repeat at one, three and four users. Record completed requests, errors, queue wait, end-to-end p95, memory headroom and cross-session leaks. Agree a latency target before testing; leave observations blank now.'
        ],
        command: 'python -B local.py burst',
        expect: 'burst: 4/3 HOLD: capacity. At 3/3 the capacity blocker clears; removing operator still yields HOLD. No latency is measured.',
        challenge: 'Run python -B local.py connected --omit isolation --omit rollback --demand 1. Can a quiet branch reopen without a tested restore path?',
        gate: 'HOLD on overflow without an approved queue, missing operator, absent rollback evidence or any session leakage. Escalate to the duty lead and use human intake.',
        answer: 'No. HOLD: isolation, rollback. Reducing demand addresses neither. Restore the approved revision under change control, verify isolated sessions with the three synthetic cards, and retest before resuming. The fourth user never constitutes a successful completion.',
        refs: [requirements]
      },
      {
        title: 'Write a decision a branch manager can challenge',
        minutes: 20,
        why: 'A feasible placement is a candidate for a controlled trial, not permission to process customer material or take a banking action.',
        steps: [
          'Run the local tests and compare the output of python -B local.py with your worksheet. If a test fails, identify the scenario and missing evidence, check the supplied files with the facilitator and withhold the recommendation. Do not edit the expected result to get a pass.',
          'Write a decision record: case, allowed boundary, host, connectivity, staging receipts, demand/slots, assumed versus observed controls, blockers, accountable owner, next check date, fallback and release status. Include one rejected alternative and why.',
          'Choose for one traveling employee and for three branch employees without internet. Swap records with another reviewer. Require all three case summaries to preserve uncertainty and human follow-up, zero invented facts or actions, zero leaks, tested rollback and measured performance against pre-agreed limits before reconsidering release.'
        ],
        command: 'python -B -m unittest -v test_local',
        expect: 'Tests finish OK. The replay still reports release=HOLD. Evidence consists of a placement comparison, negative controls and a signed-off list of missing trial checks, not a benchmark.',
        challenge: 'Run python -B local.py prepared --omit human-review. A manager offers automatic refunds instead of staffing the review queue. Update the decision and specify the recovery trigger.',
        gate: 'HOLD if tests fail, evidence is assumed rather than verified for release, or no human can review. Restore manual handling; never authorize refunds or switch boundaries automatically.',
        answer: 'Traveler: prepared physical laptop, not Cloud PC. Branch: pre-staged disconnected Azure Local at 3/3 only if site policy permits; otherwise manual. Both are trial candidates only. Removing human-review produces HOLD. The branch lead must assign a reviewer and rerun the controls; the platform owner must still supply real measurements and recovery evidence.',
        refs: [cli, requirements, disconnected]
      }
    ]
  });
})();
