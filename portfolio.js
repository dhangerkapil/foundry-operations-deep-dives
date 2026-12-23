'use strict';

function portfolioReview(){
  link(main,'← Back to token economics','#finops');
  const banner=box(main,'playlistIntro');
  intro('Applied playlist · 35 min · No account required','Run a monthly AI spend review','Make a funding recommendation for two research desks. Change the workload, reconcile reports, then decide whether more usage is justified. This is a synthetic planning model, not a billing estimator or a reproduction of a Microsoft portal.',banner);
  head(main,'1. Estimate demand · 10 min');
  p(main,'Three independent charges: 40 fixed seats at $20, a pooled credit workload and a separate Foundry workload. The same charge must never appear in two ledgers. All rates below are invented.');
  const controls=box(main,'grid portfolioControls');
  function picker(title,options){
    const field=el(controls,'label',title);const control=el(field,'select');
    for(const [value,text] of options){el(control,'option',text).value=value;}
    return control;
  }
  const usage=picker('Monthly credit demand',[['5000','Quiet · 5,000'],['9000','Expected · 9,000'],['18000','Close · 18,000']]);
  usage.selectedIndex=1;
  const funding=picker('Credit funding',[['meter','Metered · $0.05 per credit'],['block','Block · $400 for 10,000 plus excess']]);
  const report=picker('Evidence cutoff',[['old','Yesterday’s credit export'],['same','Same month-end cutoff']]);
  const sponsor=picker('Agent accountability',[['none','Sponsor missing'],['owner','Named sponsor and current authorization']]);
  const outcome=picker('Outcome audit',[['clean','95 useful · no critical defect'],['bad','95 useful · one critical disclosure'],['low','82 useful · no critical defect']]);
  const reset=el(main,'button','Restore starting assumptions');
  p(main,'The block expires monthly. Excess costs $0.05 per credit. The Foundry invoice covers 20 million ordinary input tokens at $2 per million and 5 million output tokens at $8 per million. Compare dollars only after pricing each independent meter.');
  head(main,'2. Reconcile and control · 10 min');
  const totals=box(main,'callout');totals.setAttribute('aria-live','polite');
  p(main,'The credit export lags the operational count by 500 credits until both cover the same period. Reconcile units even if a prepaid block hides a difference in dollars. The $1,500 budget is for all three ledgers. Notify finance at 80%; freeze optional expansion above budget. These are workshop rules, not automatic Azure enforcement.');
  head(main,'3. Decide whether to expand · 15 min');
  const decision=box(main,'callout');decision.setAttribute('aria-live','polite');
  p(main,'Finance verifies $1,400 in avoided external fees for the period, independent of staff time. Each useful draft frees four minutes; every other draft requires three extra minutes. There are 100 drafts. Time returned is not a cash receipt. Require 90 useful drafts, no critical defects, complete evidence and a named owner before considering expansion.');
  function update(){
    const units=Number(usage.value),block=funding.value==='block';
    const credits=block?400+Math.max(0,units-10000)*.05:units*.05;
    const cost=800+credits+80,lag=report.value==='old'?500:0;
    const useful=outcome.value==='low'?82:95;
    totals.replaceChildren();decision.replaceChildren();
    el(totals,'strong',`Projected total $${cost} · ${cost>1500?'above budget':cost>=1200?'notify finance':'below alert threshold'}`);
    p(totals,`Seats $800 + credit plan $${credits} + Foundry $80. Unused block: ${block?Math.max(0,10000-units):0} credits. Export ${units-lag} vs operational ${units} credits. ${lag?'Provisional: refresh the export.':'Units reconciled.'}`);
    const holds=[lag&&'cutoffs differ',sponsor.value==='none'&&'missing sponsor',outcome.value==='bad'&&'critical disclosure',useful<90&&'below quality floor',cost>1500&&'budget exceeded'].filter(Boolean);
    el(decision,'strong',holds.length?'Hold expansion: '+holds.join('; '):cost>1400?'Optimize before expanding':'Eligible for a controlled expansion trial');
    p(decision,`Net cash impact: ${cost>1400?'−':''}$${Math.abs(1400-cost)} · capacity returned: ${useful*4-(100-useful)*3} min · $${(cost/useful).toFixed(2)} per useful draft.`);
  }
  window.onpageshow=()=>setTimeout(()=>{if(controls.isConnected)update();},0);
  controls.onchange=update;reset.onclick=()=>{for(const c of controls.querySelectorAll('select'))c.selectedIndex=c===usage?1:0;update();};update();
  list(main,['Align the dates and assign a sponsor. Record the cheaper plan at expected demand. Change only the demand to quiet and explain the cost of idle capacity.','Select the closing surge. Identify the budget gap even with the cheaper plan. Do not hide it by assigning shared charges to another desk.','Restore expected demand. Introduce a critical disclosure. Name the control owner, the previous approved route and the proof required to reopen.']);
  fold(main,'Worked comparison','At 9,000 credits the block saves $50. At 5,000 it costs $150 more. At 18,000 the block costs $800 and total spend is $1,680, $180 above budget. A disclosure stops expansion even when the same 95 drafts were useful. Suspend the affected route and replay a revoked-user case before considering a new trial.');
  const offline=location.protocol==='file:';
  function resource(parent,label,path){
    const a=link(parent,label,path);
    if(offline){a.target='_blank';a.rel='noopener';}
    else a.download=path.split('/').pop();
  }
  if(offline)p(main,'Offline: copy decision.md and the notebooks folder from the extracted kit into your working copy. Edit the record in a text editor and open .ipynb files in VS Code or Jupyter. Links open separately and may show raw text.');
  resource(main,offline?'Open the review record':'Download the review record','decision.md');
  head(main,'Reproduce the decisions in Python');
  p(main,'Use the complete kit. Run the extension at the end of each notebook after its core cells. Each scenario has its own numbers; do not pool results. Start with attribution and context, then test funding, governance, resilience, evaluation costs, cash impact and monitoring.');
  const more=box(main,'list');
  for(const id of [6,7,10,11,19,27,30,34]){
    const [slug,title]=pathways[id-6];resource(more,`${slug.slice(0,2)} · ${title}`,`notebooks/${slug}.ipynb`);
  }
  link(more,'Research and source map (Markdown)','NAVIGATOR.md');
  ref(more,'Learn · Planning, control and business value','https://learn.microsoft.com/en-us/training/paths/understand-ai-spend-measure-value/');
}
