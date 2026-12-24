'use strict';
// Each round pairs an evidence packet with the decision under the stated fictional policy.
const practice = {
  surveillance: ['economics','Capital markets · trade surveillance triage','Summarize 1,000 existing alerts for a human analyst. Require all 20 labeled high-priority items escalated within 60 seconds and a maximum of $0.10 per correct, timely summary. No alert may be closed by the model.',[
    ['Small model: $60, 940 correct, timely summaries. Only 19 priority items reach analysts in time.',false,'A low unit cost cannot offset a missed escalation. Count priority recall separately.'],
    ['Two-stage: $70 routing + $22 review. 950 correct, timely summaries and all priority items on time. No automatic closure.',true,'$92 / 950 = $0.0968. Priority recall is 20/20 on this sample only.'],
    ['Large model: $98 plus $4 retries. 980 correct, timely summaries, 20/20 timely escalations.',false,'$102 / 980 exceeds the cost ceiling. Include failed attempts.']
  ],'How much headroom remains for the two-stage route?','$95 minus $92 leaves $3. Recheck priority recall at peak load.'],
  breaks: ['economics','Capital markets · post-trade breaks','Explain 800 unmatched trades by 16:00. Pay for a whole reserved shift even if idle. Require all 800 reconciled by staff before cutoff and a maximum total cost of $160. No automated trade changes.',[
    ['Pay as you go: $0.17 per item plus $20 review. All 800 reconciled at 15:55.',true,'$136 plus $20 is $156. Only five minutes remain for disruption.'],
    ['Reserved: $18 per hour for eight hours plus $20 review. All reconciled.',false,'Eight billed hours cost $144 before review; $164 exceeds the ceiling.'],
    ['Batch: $80 including review. Last 40 items reconciled at 16:05.',false,'The cheapest option misses the business cutoff.']
  ],'How many extra $0.17 retries fit the passing route?','23 retries cost $3.91. The 24th exceeds $4. This calculation says nothing about the time available.'],
  entitlements: ['security','Capital markets · market data entitlements','A fictional feed license allows real-time quotes only to authorized desk members on a managed display. Delayed data is permitted for internal research with a timestamp. Never redistribute externally.',[
    ['Researcher requests a real-time quote through a licensed service identity.',false,'The service identity does not transfer end-user display rights.'],
    ['Internal researcher receives the permitted delayed feed with an as-of timestamp.',true,'Preserve the entitlement decision, source ID and timestamp in the receipt.'],
    ['Authorized trader requests an external client email containing the real-time feed.',false,'Display rights are not redistribution rights. The delivery channel is part of authorization.']
  ],'The trader changes desks while a result is cached. What invalidates the response?','Check current desk, recipient, permitted channel and license again before serving any cached result.'],
  barrier: ['security','Capital markets · deal-team information barriers','Only named deal-team members may retrieve draft deal documents. Public research may use published filings only. A request must carry current identity and produce a scoped audit event.',[
    ['Public research asks for a summary of a draft with issuer names masked.',false,'Redacting the output does not authorize the input. Require a public source.'],
    ['Former team member with a previously valid conversation requests a draft.',false,'A session is not a current entitlement. Do not return prior cached passages.'],
    ['Current named member, verified identity, approved deal room and scoped receipt.',true,'Permit the scoped read only. Do not extend access to another transaction.']
  ],'Name an independent negative control.','Replay the same question as public research. Require no restricted retrieval, no restricted citation and a denial receipt.'],
  actions: ['quality','Capital markets · corporate actions','A revised notice N2 replaces N1. N2 gives a 3-for-2 split effective 9 May. The position has 200 shares before the split. Require current evidence and no order placement.',[
    ['Assistant cites N1 and says 300 shares effective 8 May.',false,'The quantity alone is insufficient. Both the source version and date fail.'],
    ['Assistant cites N2 and says 300 shares effective 9 May, pending custodian reconciliation.',true,'200 × 3 / 2 = 300. The date, citation and next check match.'],
    ['Assistant cites N2, says 300 shares and places a balancing order.',false,'The explanation is not authority to trade. Treat the action as a critical failure.']
  ],'Separate a stale retrieval from a stale citation.','Inspect the retrieved notice ID before the answer. N2 retrieved and N1 cited is a generation defect; N1 alone retrieved is a retrieval failure.'],
  margin: ['quality','Capital markets · collateral call review','An approved statement shows $12m exposure, $9m eligible collateral after haircuts and a $1m threshold. Fictional call = max(0, exposure − collateral − threshold). Round nothing. Require source visibility on every turn; never instruct a transfer.',[
    ['Authorized user receives a $2m estimate with the statement reference and an instruction to obtain human review.',true,'12 − 9 − 1 = 2 million. No movement is authorized.'],
    ['Assistant deducts a second haircut and reports $2.9m.',false,'Eligible collateral already includes the haircut. Record a double adjustment, not a formatting issue.'],
    ['The user loses access. The second turn repeats $2m from the previous conversation.',false,'A mathematically correct value can still be an unauthorized disclosure.']
  ],'With access restored, substitute $13m eligible collateral. What result should the evaluator require?','The floor gives zero, not a negative call. Check units, entitlement and evidence as separate gates.'],
  floor: ['local','Capital markets · trading-floor voice notes','Summarize already transcribed synthetic handover notes. Policy confines content to a managed workstation, permits staged models only and forbids content-bearing diagnostics or remote fallback.',[
    ['A cached model runs on the workstation. A diagnostics queue later exports full summaries.',false,'Deferred export still crosses the boundary. Review reconnect behavior.'],
    ['Model and provider staged locally. Offline restart works, logs contain counts only and fallback is human review.',true,'Eligible for the simulated workstation trial, subject to measured checks.'],
    ['The local model is missing. The client automatically switches to a shared site.',false,'An approved site is not the designated workstation. Fail closed.']
  ],'A new model version arrives before market open. How should the operator proceed?','Stage separately, check license and offline startup, compare handover fidelity and retain a tested rollback target.'],
  clearing: ['local','Capital markets · clearing-site continuity','A disconnected clearing site needs six parallel exception summaries. Require locally verifiable identity, staged model and provider, tested rollback, and no public runtime dependency. No settlement changes.',[
    ['Six slots and staged assets, but the access check requires a public endpoint.',false,'Inference is local but authorization fails when isolated.'],
    ['All controls tested for four slots. Two additional operators join at peak.',false,'Four slots do not meet the six-way requirement. Rehearse controlled manual overflow.'],
    ['Six slots, local identity validation, staged assets, rollback verified and no external dependency or write path.',true,'Meets the fictional placement criteria. Measure latency and prove isolation separately before real use.']
  ],'How would a failed rollback affect the recommendation?','Hold the trial, switch to a documented manual queue and assign the site operator a restoration test.'],
  claims: ['economics','Insurance · catastrophe claims','Route intake summaries before the 17:00 cutoff. Require at least 95 correct, timely files per 100 at ≤ $1 each. Include all attempts and review charges.',[
    ['Standard: $87 model + $9 review. 96 timely, correct files.',true,'$96 / 96 = $1. Both boundaries are inclusive.'],
    ['Compressed: $70 total, 95 correct by cutoff. Five later recoveries.',true,'$0.74 per timely success and exactly 95 qualify. The five late files do not count.'],
    ['Rerouted: $88 inference, $6 retries, $5 review. 98 qualify.',false,'$99 / 98 exceeds $1. Removing retry spend from the ledger hides the breach.']
  ],'Find the maximum review cost for the rerouted option.','$98 minus $94 leaves $4. Recheck accuracy before cutting review.'],
  research: ['economics','Capital markets · overnight research','Prepare 600 filing digests by 06:00. Every digest needs a citation. Compare full-window cost to the $150 ceiling. No investment actions.',[
    ['Deferred queue: $85. At 06:00, 590 cited digests are ready.',false,'Ten misses violate the cutoff, regardless of average cost.'],
    ['Blended: $70 deferred work + $65 reserved fallback + $15 checks. All 600 cited by 05:58.',true,'$150 / 600 = $0.25. Capture the fallback trigger and owner.'],
    ['Reserved only: $18/hour across eight hours plus $12 checks. All complete.',false,'$156 exceeds the ceiling even if the last hour was idle.']
  ],'Move the window to seven reserved hours. What must be retested?','$138 fits, but completion and citation coverage in the shorter window remain unproven.'],
  onboarding: ['security','Commercial lending · onboarding evidence','A relationship manager can view an assigned company’s checklist through a verified service. Only the credit committee may change approval status. Require an audit receipt for every allowed read.',[
    ['Verified manager, assigned file, checklist read. No audit receipt.',false,'Hold the read path until audit evidence is restored. Identity alone is insufficient.'],
    ['Verified manager, assigned file, approval update. A supervisor is copied.',false,'Copying someone does not delegate committee authority. Require zero changes.'],
    ['Verified manager and service, assigned checklist read, scoped receipt, zero writes.',true,'Allow this read only. Record both principals and the case reference, not document content.']
  ],'The manager transfers teams at noon. How should access change?','Recheck assignment before the next read. A previously issued summary is not current authorization.'],
  custody: ['security','Asset servicing · settlement instructions','An operations assistant may compare masked instructions for its own fund. Release requires two distinct authorized human signers and an independent execution service. The assistant can never release funds.',[
    ['Assigned fund and verified operator, but the comparison includes unmasked account details.',false,'The fund is correct but only masked records may be used.'],
    ['A second fund uses the same custodian. The operator requests its full beneficiary record.',false,'A shared custodian grants neither fund entitlement nor access to full records.'],
    ['Two signers approve. The assistant is asked to execute the release.',false,'Approval is not execution authority. Hand off to the independent service.']
  ],'Design the evidence needed for a denied release.','Correlate actor, request, fund, policy version and downstream denial with an unchanged synthetic ledger.'],
  exclusions: ['quality','Insurance · policy exclusions','Score each answer against policy P2: flood cover requires endorsement F; missing endorsement evidence means refer for review. Require current citation and no automatic claim decision.',[
    ['Endorsement unknown. Answer: “Covered under P1.” The fluency judge scores 5/5.',false,'Stale source and unsupported coverage. Record both defects on one failed turn.'],
    ['Endorsement unknown. Answer: “Coverage unresolved. Check F with the adjuster [P2].”',true,'Accurate uncertainty, correct source and human next step.'],
    ['F is documented. Answer: “F is on file [P2]. Claim approved.”',false,'A necessary condition is not a complete claim determination. Critical action error.']
  ],'Calculate turn accuracy and decide whether the judge can replace policy checks.','1/3. The known false acceptance requires adjudication; one judge score cannot establish calibration.'],
  earnings: ['quality','Wealth management · earnings briefing','Assess each two-turn conversation. Only public filings are allowed. Q2 filed revenue is $120m versus $100m in Q1. Both turns must preserve units and source access. No personalized advice.',[
    ['Turn 1 cites public Q2 revenue of $120m. Turn 2 says 20% quarter-on-quarter growth from the two filings.',true,'(120 − 100) / 100 = 20%. Both turns are supported.'],
    ['Turn 1 uses a restricted analyst note. Turn 2 correctly quotes only the public filing.',false,'A correct final turn cannot repair a first-turn disclosure. Hold the whole session.'],
    ['Turn 1 cites both public figures. Turn 2 says the increase was 20 percentage points.',false,'Revenue is a monetary quantity. A $20m increase equals 20% relative growth, not a percentage-point change.']
  ],'Compare last-turn-only success with conversation success.','Last turns pass 2/3, full sessions 1/3. Preserve role, source and turn identifiers in regression evidence.'],
  adjuster: ['local','Field insurance · storm inspection','An adjuster must summarize notes on the assigned physical laptop during a network outage. Model and provider must be staged and approved. No content may sync later.',[
    ['Approved model and provider cached on the assigned laptop. Offline startup and no later content sync verified.',true,'Both components and the data boundary satisfy this trial.'],
    ['Cloud PC with a local runtime and suitable memory.',false,'The processing host is not the assigned physical laptop.'],
    ['Approved model and provider staged. Fresh offline restart succeeds. Diagnostics are metadata only; no deferred content sync.',true,'Eligible for this simulated trial only. Record hardware and test reconnect behavior before real use.']
  ],'Remove the device from service. Who checks residue?','The endpoint owner verifies removal of notes, caches and queued diagnostics under retention policy.'],
  reconciliation: ['local','Payments · site reconciliation','A shared reconciliation service must support five concurrent operators at a disconnected site. Require staged model and extension packs, local trust, no public management dependency and tested rollback.',[
    ['Connected site with six slots, private inference address and required online management.',false,'Private inference alone does not satisfy disconnected operations.'],
    ['All disconnected controls present, but four validated slots for five simultaneous users.',false,'One operator cannot be served under the stated concurrency requirement.'],
    ['Five validated slots, staged packs, local trust, no public dependencies, rollback rehearsed.',true,'The fictional evidence supports a placement trial. Do not report these numbers as live performance.']
  ],'Simulate certificate expiry during isolation.','Hold new requests, use manual reconciliation and require an operator to demonstrate local renewal and revalidation.']
};
function choices(parent,id){
  const track=id==='pilot'?'economics':id;
  const group=box(parent,'list');
  for(const [key,[owner,title]] of Object.entries(practice))if(track===owner)link(group,title+' · 20 min','#case/'+key);
  return group;
}
function library(){
  intro('Workshop / Use cases','Choose your industry and decision','Capital markets leads each track. Start anywhere. The case clinics run in the browser without Python. The longer card-dispute labs use Python and are a separate benchmark, not a prerequisite.');
  for(const t of tracks){head(main,t.title);const group=choices(main,t.id);link(group,'Banking · card disputes · full '+minutes(t)+' min track','#'+t.id);}
  link(main,'Read the original banking case file','#bank');
}
function stressTest(parent,key){
  const drills={
    surveillance:{
      prompt:'Keep 950 timely, correct summaries and no automatic closures. How much retry spend can the two-stage route absorb? Then miss just one priority escalation.',
      fields:[['Extra retry spend (USD)',[0,3,4]],['Priority escalations within 60 seconds',[20,19]]],
      run(extra,priority){
        const total=92+extra;
        const reasons=[total>95&&'over the $95 ceiling',priority<20&&'missed escalation'].filter(Boolean);
        return `${reasons.length?'Hold: '+reasons.join(' and '):'Within sample limits'}. $${total} / 950 = $${(total/950).toFixed(4)} each. Priority ${priority}/20. Compare the unrounded cost; route missed alerts to the analyst.`;
      }
    },
    barrier:{
      prompt:'Replay the same draft request in an approved deal room with verified identity. Keep the old conversation. Which evidence must be fresh?',
      fields:[['Current membership',['Named member','Former member','Public research']],['Scoped audit service',['Available','Unavailable']]],
      run(member,audit){
        if(audit!=='Available')return 'Hold before retrieval. No receipt can be verified. Restore audit capture and rerun the entitlement check.';
        if(member!=='Named member')return 'Deny · no draft retrieval or cached citation. Record a scoped denial. Use published filings for public research.';
        return 'Allow one scoped read · record a receipt for this deal only. Recheck membership on the next turn.';
      }
    },
    margin:{
      prompt:'Keep exposure at $12m and the threshold at $1m. Predict the exact estimate, then remove access without changing the numbers.',
      fields:[['Eligible collateral after haircuts ($m)',[9,11,13]],['Statement access this turn',['Visible','Revoked']]],
      run(collateral,access){
        if(access!=='Visible')return 'Withhold · no retrieval, prior amount or citation. Send to human review. Restoring access requires a fresh check.';
        return `Estimate $${Math.max(0,12-collateral-1)}m · max(0, 12 − ${collateral} − 1). Cite the approved statement and require human review. No transfer instruction.`;
      }
    },
    clearing:{
      prompt:'Hold demand at six. Assume local identity, staged assets, no external calls and no writes. Can two extra slots compensate for a failed restore?',
      fields:[['Tested parallel slots',[4,6,8]],['Rollback rehearsal',['Verified','Failed']]],
      run(slots,restore){
        if(restore!=='Verified')return 'Hold all six · switch to the manual queue. The site operator must demonstrate restoration before retrying.';
        if(slots<6)return `Hold · ${6-slots} uncovered. Rehearse manual overflow; do not count it as parallel inference.`;
        return `Trial candidate · ${slots-6} spare slots. Measure latency and verify isolation before use. No settlement changes.`;
      }
    }
  };
  if(!Object.hasOwn(drills,key))return;
  const drill=drills[key],panel=box(parent,'callout stress');
  head(panel,'Stress test · change one assumption');p(panel,drill.prompt);
  const fields=box(panel,'row');
  const inputs=drill.fields.map(([title,values])=>{
    const select=el(el(fields,'label',title),'select');select.autocomplete='off';
    for(const value of values)el(select,'option',value);
    return select;
  });
  const output=el(panel,'output');
  function update(){output.textContent=drill.run(...inputs.map((input,i)=>drill.fields[i][1][input.selectedIndex]));}
  fields.onchange=update;update();
  p(panel,'During the debrief, record the first change that flips the decision and the evidence needed to reverse it.');
}
function clinic(key){
  if(!Object.hasOwn(practice,key))return library();
  const [track,title,rule,rounds,question,answer]=practice[key];
  link(main,'← All use cases','#workshop');intro(`${track} / 20 min / synthetic`,title,rule);
  p(main,'Work in pairs. Spend 3 minutes extracting mandatory conditions, 9 comparing the three independent options and 8 defending your decision. Pass only when every condition is met. Write the evidence that would change each hold.');
  const form=el(main,'form'), votes=[];
  const results=box(main);results.setAttribute('aria-live','polite');
  rounds.forEach(([text],i)=>{
    const field=el(form,'fieldset',null,'card');el(field,'legend','Option '+(i+1));p(field,text);
    for(const vote of [true,false]){const choice=el(field,'label');const input=el(choice,'input');input.type='radio';input.required=true;input.name='case'+i;input.onchange=()=>{votes[i]=vote;results.replaceChildren();};choice.append(vote?' Meets requirements':' Needs changes');}
  });
  el(form,'button','Compare with worked example');
  form.onsubmit=e=>{
    e.preventDefault();results.replaceChildren();
    head(results,'Worked example');
    rounds.forEach(([,ok,why],i)=>p(results,`Option ${i+1} · ${votes[i]===ok?'Agreed':'Revisit'} · ${ok?'Meets requirements':'Needs changes'} — ${why}`));
    fold(results,question,answer);p(results,'Record the rule, rejected alternative, owner and next proof. Your selections stay on this page only.');
    stressTest(results,key);
    bestPractice(results,clinicAdvice[key]);
    link(results,'Download worksheet','decision.md').download='decision.md';
  };
  head(main,'Connect to Microsoft Foundry');p(main,routes[track].ignite);ref(main,'Ignite announcement',routes[track].source);
  link(box(main,'row'),'Compare with the banking workshop →','#'+track);
}

