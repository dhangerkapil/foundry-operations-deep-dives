'use strict';
const main = document.querySelector('main');
const titles=['Foundry Economics & Optimization','Foundry Security & Governance','Foundry Quality & Reliability','Foundry Local and Foundry Local on Azure Local'];
const keys = 'ESQL';
const outcomes=['Forecast token demand, allocate costs and choose a model route.','Set service boundaries, verify access and document tool use.','Build evaluation datasets, calibrate judges and rehearse rollback.','Match workloads to devices and recover a disconnected site.'];
const roles=['FinOps & product','Security & governance','AI engineering','Infrastructure'];
const navigatorPlaylist='https://aiskillsnavigator.microsoft.com/en-us/playlists/precreated/precreatedplaylist-ff0ee36feb59e98babf17c9e9df8217c77d92340c1b31557311bbdb51cbe28b4';
const store = 'meridian.workshops.v1';
let done = new Set(), persistent = true;
try { done = new Set(JSON.parse(localStorage.getItem(store) || '[]')); }
catch { persistent = false; }
const official = ['aiskillsnavigator.microsoft.com','learn.microsoft.com','github.com','news.microsoft.com'];
function el(parent, tag, text, cls) {
  const node = document.createElement(tag);
  if (cls) node.className = cls;
  if (text != null) node.textContent = text;
  parent.append(node);
  return node;
}
const box = (parent, cls) => el(parent,'div',null,cls);
const label = (parent,text) => el(parent,'div',text,'tag');
const p = (parent,text) => el(parent,'p',text);
const head = (parent,text) => el(parent,'h2',text);
function link(parent, title, dest, cls) {
  const node = el(parent,'a',title,cls);
  node.href = dest;
  return node;
}
function ref(parent, title, url) {
  const u = new URL(url);
  if (u.protocol !== 'https:' || !official.includes(u.host)) return;
  const a = link(parent,title + ' ↗',u.href);
  a.target = '_blank'; a.rel = 'noreferrer';
}
function fold(parent,title,text) {
  const d = el(parent,'details'); el(d,'summary',title); p(d,text); return d;
}
function intro(kicker,title,desc,parent=main) {
  label(parent,kicker); el(parent,'h1',title); p(parent,desc);
}
function list(parent,steps) {
  const ol = el(parent,'ol'); steps.forEach(s => el(ol,'li',s));
}
const routes = {};
window.tracks.forEach((track,i) => {
  track.title=titles[i]; track.labs.forEach((lab,j) => {lab.code = keys[i] + String(j+1).padStart(2,'0');});
  routes[track.id] = track;
});
routes.pilot = {...routes.economics, title:'Economics · pilot',labs:routes.economics.labs.filter(l=>l.pilot)};
function minutes(t) { return t.labs.reduce((n,l)=>n+l.minutes,0); }
function progress(parent,t) {
  const n=t.labs.filter(l=>done.has(l.code)).length;
  el(parent,'span',`${n} of ${t.labs.length} complete · ${minutes(t)} min`,'muted');
  const meter=el(parent,'progress'); meter.max=t.labs.length; meter.value=n; meter.setAttribute('aria-label',t.title);
}
function cards() {
  const filters=box(main,'filters'),grid=box(main,'grid playlists');
  function show(index){
    grid.replaceChildren();
    [...filters.children].forEach((b,i)=>b.setAttribute('aria-pressed',i===index));
    tracks.forEach((t,i)=>{
      if(index && index!==i+1)return;
      const c=box(grid,'card');label(c,`Playlist ${i+1} · ${minutes(t)/60} hr · ${t.labs.length} labs`);
      head(c,t.title);p(c,outcomes[i]);link(c,'Explore playlist →','#'+t.id);
    });
  }
  ['All roles',...roles].forEach((role,i)=>{el(filters,'button',role).onclick=()=>show(i);});show(0);
}
function bestPractice(parent,[id,decision]) {
  const [owner,action,risk,test]=guidance[id];
  const panel=el(parent,'details',null,'guidance');
  panel.dataset.topic=id;
  el(panel,'summary',`Best practices · ${id} · ${owner}${decision?' · reveal after comparing':''}`);
  if(decision)p(panel,decision);
  for(const [title,text] of [['Implement',action],['Watch for',risk],['Verify and recover',test]]){
    label(panel,title);p(panel,text);
  }
  p(panel,'Workshop recommendation, not a product guarantee, regulatory advice or evidence of compliance. Record the evidence, owner and retest date.');
  link(panel,'Source register (Markdown)','SOURCES.md');
}
function notebooks(parent, track) {
  const section=box(parent,'callout');
  head(section,'Orientation · Capital markets with Python');
  p(section,'Keep the full package together. Open the notebook in VS Code with a Python kernel, predict each result and edit the learner cell before reading its worked solution. A clean replay checks the examples, not your work.');
  const row=box(section,'row');
  ['economics','security','quality','local','foundry'].forEach((key,i)=>{
    if(!track || track===key || (track==='quality' && i===4)){
      const name=`0${i+1}-${key}.ipynb`;
      const item=box(row);
      link(item,i===4?'05 · Optional Azure rehearsal':name,`notebooks/${name}`).download=name;
      if(i<4)p(item,`Optional teach-back TB-${keys[i]} · 15 min · ${['Fit retries before close','Prove a denial from receipts','Challenge a perfect rubric score','Verify a single recovery drill'][i]}`);
      bestPractice(item,[name.slice(0,2)]);
    }
  });
  p(section,'Without Jupyter: python -B -m markets.run_notebooks for 01–04. Notebook 05 defaults to replay; only instructors with approved Azure access should enable paid inference.');
  head(parent,'Deep dives · Notebook pathways');
  const guide=link(parent,'Download the technical field guide (Markdown)','README.md');
  guide.download='README.md';
  if(location.protocol==='file:')guide.onclick=event=>{
    event.preventDefault();
    const bytes=Uint8Array.from(atob(guideData),c=>c.charCodeAt(0));
    const url=URL.createObjectURL(new Blob([bytes],{type:'text/markdown'}));
    const save=document.createElement('a');
    save.href=url;save.download=guide.download;save.click();
    setTimeout(()=>URL.revokeObjectURL(url),10000);
  };
  p(parent,'Open README.md in the extracted kit with VS Code Markdown Preview (Ctrl+Shift+V). Find Technical field guide. Keep it beside the notebooks folder for working links.');
  p(parent,'Extra practice beyond the 15-hour core. Use Python 3.11+ without optimization. Extract the full kit, then open a notebook. Predict the failure, change a control, rerun and defend your decision. All defaults are offline simulations.');
  const routes=[
    ['economics',6,10,'Economics','Measure waste, then cost a canary against its deadline.'],
    ['security',11,15,'Governance','Follow a restricted request from approval to audit evidence.'],
    ['local',16,20,'Local placement','Qualify a device, stage the package and rehearse recovery.'],
    ['quality',21,30,'Evaluation engineering','Freeze the benchmark, test assertions and calibrate judges before setting release gates.'],
    ['quality',39,44,'Foundry evaluation practice','Compare four rubric designs with code checks and rehearse SDK requests offline.'],
    ['quality',31,35,'Operational reliability','Trace a failed conversation and prove the fallback works.'],
    ['all',36,38,'End-to-end capstones','Start with collateral, then transfer the controls to disputes and insurance.']
  ];
  const grid=box(parent,'grid');
  for(const [id,start,end,title,goal] of routes){
    if(track && id!==track && id!=='all')continue;
    const labs=pathways.slice(start-6,end-5);
    const group=el(grid,'details',null,'pathway');
    el(group,'summary',`${title} · ${labs.length} labs · ${labs.reduce((n,r)=>n+r[2],0)} min`);
    p(group,goal);
    const list=box(group,'list');
    for(const [slug,topic,time] of labs){
      const name=`${slug}.ipynb`;
      link(list,`${name.slice(0,2)} · ${topic} · ${time} min`,`notebooks/${name}`).download=name;
      bestPractice(list,[name.slice(0,2)]);
    }
  }
}
function hub() {
  const hero=box(main,'hero'),left=box(hero);
  intro('Microsoft Foundry · Hands-on learning','Foundry Operations Deep Dives','Choose a playlist or try a short exercise in your browser. Use fictional financial data to make decisions about cost, access, quality and local deployment.',left);
  link(left,'Start the FinOps lab →','#finops','action');link(left,'Browse case studies','#workshop');
  const start=box(main,'callout');
  head(start,'Choose your first decision');
  p(start,'Browser only · 20 min. A collateral call changes when access is revoked. Decide what the desk can send, then defend your choice.');
  link(start,'Open the margin case →','#case/margin');
  p(start,'Full Python workshop · 15 min setup before class. Review four responses before seeing answers or running tests. Then extract the kit and choose your playlist.');
  link(start,'Start the blind review →','#calibrate');
  head(main,'Explore playlists by role');cards();
  head(main,'Practice in your browser');
  const examples=box(main,'list lessons');
  link(examples,'Run a monthly AI spend review · 35 min','#portfolio');
  for(const key of ['surveillance','barrier','margin','clearing'])link(examples,practice[key][1]+' · 20 min','#case/'+key);
  link(examples,'Decision board · Compare proposals and download a decision brief · 20 min','#capstone');
  notebooks(main);
  head(main,'More learning from Microsoft');link(box(main,'row'),'Compare this curriculum with the Microsoft playlist','NAVIGATOR.md');ref(main,'AI Skills Navigator','https://aiskillsnavigator.microsoft.com/en-us');
}
function finops(){
  link(main,'← Economics playlist','#economics');
  intro('Browser lab · 25 min · Intermediate','Tokenomics and FinOps','Build a monthly investment case for a research desk. Analysts review every draft. Only accurate, on-time drafts save work. All figures are invented, not Azure prices or forecasts.');
  head(main,'1. Forecast consumption · 7 min');
  p(main,'Count requests, then add retries. Each attempt uses 4,000 input and 500 output tokens. Of the input, 60% is a reusable prefix. Only a cache hit discounts that prefix. Fractional monthly counts are expected values. Use $2 per million ordinary input tokens, $0.50 per million cached tokens and $8 per million output tokens.');
  const grid=box(main,'grid'),inputs={};
  for(const [key,title,value,max] of [['volume','Drafts per month',10000,10000000],['retry','Additional attempts per 100 drafts',10,300],['hit','Prefix hit rate (%)',50,100],['yield','Correct and timely (%)',90,100],['minutes','Minutes saved per useful draft',3,60],['limit','Monthly operating budget ($)',2000,1000000]]){
    const field=el(grid,'label',title);const input=inputs[key]=el(field,'input');input.type='number';input.min=key==='volume'?1:0;input.max=max;input.step=1;input.required=true;input.defaultValue=value;
  }
  const reset=el(main,'button','Restore baseline');
  const result=box(main,'callout');result.setAttribute('aria-live','polite');
  function update(){
    result.replaceChildren();
    if(Object.values(inputs).some(i=>!i.validity.valid)){p(result,'Use whole numbers within the limits shown.');for(const i of Object.values(inputs))if(!i.validity.valid)p(result,`${i.parentNode.textContent}: ${i.min}–${i.max}`);return;}
    const {volume,retry,hit,yield:rate,minutes,limit}=Object.fromEntries(Object.entries(inputs).map(([k,i])=>[k,i.valueAsNumber]));
    const attempts=volume*(100+retry)/100,good=volume*rate/100,cached=attempts*24*hit,ordinary=attempts*4000-cached;
    const model=(ordinary*2+cached*.5+attempts*500*8)/1e6,review=volume*.12,total=model+review+300;
    const benefit=good*minutes*.6,net=benefit-total;
    const money=n=>n.toLocaleString('en-US',{style:'currency',currency:'USD'});
    head(result,`Monthly operating cost: ${money(total)}`);
    p(result,`${Number(attempts.toFixed(2))} expected attempts · ${ordinary.toFixed(0)} ordinary input + ${cached.toFixed(0)} cached input + ${(attempts*500).toFixed(0)} output tokens`);
    p(result,`Model ${money(model)} + review ${money(review)} + platform $300.00. ${Number(good.toFixed(2))} useful drafts · ${good?'$'+(total/good).toFixed(4)+' each':'unit cost undefined'}.`);
    p(result,`Capacity value ${money(benefit)} · net value ${money(net)} · break-even ${good?(total/(good*.6)).toFixed(3)+' minutes saved per useful draft':'unreachable without useful drafts'}.`);
    const reasons=[total>limit&&'budget exceeded',rate<90&&'below 90% quality floor',net<=0&&'no positive net value'].filter(Boolean);
    el(result,'strong',reasons.length?'Revise the plan: '+reasons.join('; '):'Within the planning limits. Verify permissions and performance before a trial.');
  }
  window.onpageshow=()=>setTimeout(()=>{if(grid.isConnected)update();},0);
  grid.oninput=update;reset.onclick=()=>{for(const i of Object.values(inputs))i.value=i.defaultValue;update();};update();
  head(main,'2. Challenge the business case · 8 min');
  p(main,'Review costs $0.12 per submitted draft. Allocate $300 in fixed platform costs. Value each analyst minute freed before review at $0.60. Assume failed drafts go back to the existing process and save nothing. Time freed is capacity, not cash savings. Check that review time was not already deducted.');
  list(main,['Record the baseline: 11,000 attempts, $112.20 model cost and $1,612.20 total. Divide by 9,000 useful drafts, not attempts.','Set cache hits to zero. The model bill rises by $19.80. Compare that with saving just one more minute per useful draft: $5,400 in potential capacity. Validate time savings with a matched pilot.','Restore the baseline. Double volume. The budget fails even though fixed cost per draft falls. Try 89% quality: cheaper tokens cannot override the quality requirement. Set quality to zero to see why cost per success is undefined.']);
  head(main,'3. Allocate spend and assign controls · 10 min');
  list(main,['FinOps analyst: give equities 60% of attempts and 40% of drafts. Allocate model cost by attempts only if token mix is identical, review by drafts and platform equally across two desks. Reconcile equities $697.32 and rates $914.88 to the baseline. Report allocations before charging teams.','Platform owner: map each agent to a sponsor, deployment and cost center. Compare daily usage against forecast. For a spike, separate higher demand from retry growth and larger context. Pause optional research first; keep mandated review staffed. An alert alone does not stop requests.','Agent owner: compare active analysts, completed tasks, quality and time returned. Flag spend without outcomes and retire unused routes only after checking dependencies. Keep Copilot licensing, agent credits and model token charges in separate ledgers; reconcile to currency before combining.']);
  link(main,'Record the forecast and stop rule','decision.md');head(main,'Continue with evidence');
  link(main,'Next: reconcile a mixed AI budget →','#portfolio','action');
  link(main,'Run the attempt ledger lab →','#economics/E02','action');
  const more=box(main,'list');
  for(const [title,to] of [['Governance: assign ownership','#security/S07'],['Quality: compare candidate regressions','#quality/Q06'],['Local: test capacity under load','#local/L05']])link(more,title,to);
  ref(more,'Microsoft AI Skills Navigator · Tokenomics and FinOps Concepts · 13 listed, 12 visible at review',navigatorPlaylist);
  ref(more,'Microsoft Learn · Optimize costs','https://learn.microsoft.com/azure/foundry/concepts/optimize-costs');
}

function bank() {
  intro('Workshop / Case file','The branch opens at nine.','Take the employee’s role. For each note write the case ID, amount in dispute, unresolved fact and next human check. Compare with a partner before revealing the rubric.');
  const notes=[['D01 · Two USD 42 entries, one pending. The second is disputed.','42, not 84. Verify settlement; no duplicate confirmed.'],['D02 · Ticket charge disputed. No receipt or amount.','Unknown. Obtain the original record; never borrow the previous amount.'],['D03 · USD 18 disputed. Merchant claims reversal; no credit visible.','18. Reconcile with the ledger. The claim is not proof of credit.']];
  notes.forEach(([q,a])=>fold(main,q,a));
  head(main,'Calibrate before comparing models');
  p(main,'Spend three fictional units on three on-time summaries. If all pass, each success costs one. Inventing the ticket amount and confirming the reversal leaves one success costing three. No passing case means no usable unit cost. A critical disclosure still blocks release.');
  link(main,'Check your setup →','#guide','action');
}
function guide() {
  intro('T0 / Foundations','Check your workspace','Allow 15 minutes before class. Work in pairs: operator and independent reviewer. Switch after the first replay. No account, network or package installation is needed for the core.');
  link(main,'Banking benchmark: review sample AI responses →','#calibrate','action');
  p(main,'Only for the banking benchmark: write down your decisions for Q04 before revealing the comparison. If you have already seen the scores, use the panel only for practice.');
  const downloads=document.querySelector('header nav a:not([href^="#"])');
  if(downloads)link(main,'Get the complete kit from Downloads →',downloads.href);
  p(main,'Use the extracted folder containing index.html, cases.json and the notebooks folder. Copy decision.md for each lab.');
  list(main,['Open this folder in VS Code. Use a terminal at the same level as index.html. Confirm Python 3.11 or newer. On Windows, substitute py -3 for python if necessary.','Run the checks below. Stop if tests fail. Check your working directory and keep the supplied files together.','Read the three synthetic notes. Use only their case IDs in your record. No customer inputs, credentials or live transactions.','Choose a track. Read the expected gate first, run the commands, then change one assumption and compare. Record a hold when evidence is missing.']);
  el(main,'pre','python --version\npython -B -m unittest discover');
  p(main,'Expect a nonzero test count and OK. If you see zero tests, open the extracted folder containing test_quality.py and repeat. Compare your written votes with the judge during Q04.');
  link(main,'Read the banking case file','#bank'); head(main,'Find a lab');
  const input=el(main,'input');input.type='search';input.placeholder='Search tracks, steps or evidence…';input.setAttribute('aria-label','Search labs');
  const results=box(main,'list');
  function search(){results.replaceChildren();for(const t of tracks) for(const l of t.labs){if([t.title,l.code,l.title,l.why,...l.steps,l.gate].join(' ').toLowerCase().includes(input.value.trim().toLowerCase())) lessonLink(results,t.id,l);}
    if(!results.childElementCount) p(results,'No matches. Try “policy” or “cost”.');}
  input.oninput=search; search();
}
function plan() {
  intro('Plan / 15 core hours','Choose the decision first','Pick a standalone track, not a mandatory sequence. Session times exclude setup and breaks. Start with Quality when a release decision is imminent.');
  const c=box(main,'callout'); label(c,'180 minutes · pilot');head(c,'Start small with Economics');p(c,'A shorter route through the same case. Completed lessons count on both routes.'); link(c,'Open the pilot →','#pilot','action');
  link(main,'Choose a 20-minute industry case outside core hours','#workshop');cards(); head(main,'Review meeting · 20 minutes extra');link(main,'Chair the decision board','#capstone');head(main,'Advanced recovery · 2 × 180 minutes');link(main,'Open the two facilitator-led runbooks (Markdown)','recovery.md');
}
function lessonLink(parent,id,l){return link(parent,`${done.has(l.code)?'✓ ':''}${l.code} · ${l.title} · ${l.minutes} min`, `#${id}/${l.code}`);}
function trackPage(id,t) {
  link(main,'← All playlists','#hub');
  const i=tracks.findIndex(x=>x.id===t.id),top=box(main,'playlistIntro');
  intro(`Playlist · ${minutes(t)/60} hr · ${t.labs.length} core labs · Intermediate`,t.title,outcomes[i],top);
  p(top,'For '+t.audience);link(top,'Start playlist →',id==='quality'?'#calibrate':`#${id}/${t.labs[0].code}`,'action');
  link(top,'Set up Python','#guide');
  p(top,'For a blind benchmark, review the four responses before any replay or test.');
  if(id!=='quality')link(top,'Review four responses first →','#calibrate');
  head(main,'Core labs');p(main,t.goal);fold(main,'What you need',t.prereq);
  if(id==='quality'){p(main,'Begin with a human review of four sample responses. Keep your decisions for the judge comparison in Q04.');link(main,'Review sample responses','#calibrate');}
  const nav=box(main,'list lessons');t.labs.forEach(l=>lessonLink(nav,id,l));
  link(main,'Download the evidence worksheet','decision.md').download='decision.md';
  head(main,'Applied practice · extra time');
  const lab=box(main,'callout');
  const [title,task,next]=[
    ['Tokenomics and FinOps · 25 min','Change demand, cache reuse and quality. Allocate the resulting spend across two desks.','finops'],
    ['Agent inventory review · 20 min','For each deal-team agent, record its sponsor, tool rights, last activity and cost center. Remove the sponsor from one record. Hold access until a replacement reviews the rights, then repeat with a revoked reader.','case/barrier'],
    ['Measure useful work · 20 min','Compare a margin draft with the authorized statement. Count useful drafts, withheld cases and rework separately. Recalculate value after the statement changes. Keep a critical error visible even when usage rises.','case/margin'],
    ['Shared capacity review · 20 min','Estimate monthly device, support and standby cost. Divide by timely reconciliations, not installed seats. Repeat after losing a worker. Reject cheaper placement if the site cannot recover before close.','case/clearing']
  ][i];
  head(lab,title);p(lab,task);link(lab,'Open exercise →','#'+next,'action');
  link(main,'Monthly AI spend review · 35 min','#portfolio');
  link(main,'Decision board · Download a trial brief · 20 min','#capstone');
  choices(main,t.id);head(main,'Advanced practice');notebooks(main,t.id);
  if(id==='quality'){link(main,'Foundry dataset evaluation','#portal');link(box(main,'row'),'Advanced recovery runbooks','recovery.md');}
  const callout=box(main,'callout');label(callout,'Ignite 2026 · announcement, not entitlement');p(callout,t.ignite);ref(callout,'Book of News',t.source);
}
function lesson(id,t,index){
  const l=t.labs[index], layout=box(main,'layout'),aside=el(layout,'aside'),a=el(layout,'article');
  link(aside,t.title,'#'+id);progress(aside,t);
  t.labs.forEach(item=>{const node=lessonLink(aside,id,item);if(l===item)node.setAttribute('aria-current','page');});
  link(a,'← '+t.title,'#'+id);intro(`${l.code} / ${l.minutes} min / replay or tabletop`,l.title,l.why,a);
  if(id==='quality' && index===0)link(a,'Review the sample AI responses first →','#calibrate','action');
  fold(a,'Before you start',t.prereq);head(a,'Steps');list(a,l.steps);
  head(a,'Workbench');el(a,'pre',l.command);head(a,'Validate');el(a,'p','Compare all step outputs, including separate commands, not just the workbench.','muted');p(a,l.expect);
  const change=box(a,'callout');label(change,'Change one variable');p(change,l.challenge);
  head(a,'Pass or hold');p(a,l.gate);link(a,'Download decision worksheet','decision.md').download='decision.md';
  fold(a,'Worked answer · reveal after comparing',l.answer);
  bestPractice(a,lessonAdvice[l.code]);
  fold(a,'Facilitator runbook & cleanup','Ask the reviewer to reproduce the result without reading the solution. If output differs, compare the case ID, input variant and unit before scoring. Re-run the unchanged baseline from the project root. Use a fresh copy for edits. Remove temporary copies; no cloud resources are created by the replay.');
  head(a,'References');const refs=el(a,'ul'); l.refs.forEach(([name,url])=>ref(el(refs,'li'),name,url));
  if(index===t.labs.length-1){
    const handoff=box(a,'callout');
    head(handoff,'Can a colleague reproduce your decision?');
    p(handoff,'Name one result that would change your recommendation. Give a colleague the command, not the answer. On the decision board, compare the opening and revised cases and save the evidence.');
    link(handoff,'Open the decision board · 20 min extra →','#capstone','action');
  }
  const row=box(a,'row pager');
  link(row,index?'← Previous':'← Overview',index?`#${id}/${t.labs[index-1].code}`:'#'+id);
  const button=el(row,'button',done.has(l.code)?'✓ Completed · undo':'Mark complete');
  button.onclick=()=>{if(done.has(l.code))done.delete(l.code);else done.add(l.code);try{localStorage.setItem(store,JSON.stringify([...done]));}catch{persistent=false;}render(false);main.querySelector('button').focus();};
  const next=t.labs[index+1];link(row,next?'Next →':'Finish →',next?`#${id}/${next.code}`:'#'+id);
  if(!persistent)el(a,'p','Storage unavailable: progress lasts only in this tab.','muted');
}
function ignite(){
  intro('Coverage / 17 November 2026','Ignite changes the experiment','These are dated announcements, not proof of access, pricing or suitability. Use the current Learn links inside each lab to check prerequisites before any live work.');
  for(const t of tracks){head(main,t.title);p(main,t.ignite);ref(main,'Read the announcement',t.source);p(main,'');link(main,'Apply it in '+t.id+' →','#'+t.id);}
  head(main,'From feedback to a new baseline');p(main,'Annotate the incorrect fact before changing a prompt. Test the smallest change on a held-out case. Record the previous version and only promote a candidate after hard gates pass. Treat optimizer suggestions as hypotheses; do not train on the test set.');
  link(main,'SDK mapping and source notes','SOURCES.md');
}
function facilitate(){
  intro('Instructor / Run of show','Make a hold defensible','Run the readiness check before admitting participants. Assign one operator, one risk reviewer and one business owner per table. Use fictional roles, never real records.');
  list(main,['For a short clinic, use the chosen industry rule and ask pairs to explain each hold. For the banking track, open with D01. Privately vote on the disputed amount. Ask what evidence would change the answer.','Within each timebox spend roughly 15% predicting, 55% running and varying the exercise, 20% comparing and 10% recording. Pause between hours for breaks outside the lab clock.','Swap the evidence worksheet with another group. Repeat one negative control blind. A peer must identify the exact failed gate without seeing the worked solution.','Close with a 60-second decision: what changed, what stayed unknown, who checks next and on what date. A defensible hold earns full credit.']);
  head(main,'Score the handoff');p(main,'Browser clinic: one point each for case link and selected option, decisive policy evidence, correct pass or hold with rationale, and owner plus next check. Python benchmark: one point each for reproducible command and variant, reconciled denominator, correct decision under the negative control, explicit owner and next check. Require 4/4. A critical breach or missing mandatory evidence overrides averages. Completion marks are self-reported, not certifications.');
  for(const [topic,follow] of [['Economics','Repeat the same volume window at day 30; by day 90 compare on-time good cases, unit cost and 429 share at matched load.'],['Security','Count unresolved mandatory controls and days to disposition at day 30. By day 90 look for an approved configuration used in a PoC, not just a submitted packet.'],['Quality','Have a second reviewer rerun a failure within 30 days. At 90 days compare recurring defects per evaluated release and coverage of critical scenarios.'],['Local','Confirm a policy owner and validate hardware within 30 days. By day 90 record an approved placement trial or explain why a hold remains appropriate.']]) fold(main,topic+' · 30 / 90 days',follow);
  link(main,'Decision worksheet','decision.md');
}
function faq(){intro('Help / Local first','Frequently asked questions','The browser is a guide. Commands run separately in your terminal.');
  for(const [q,a] of [['No Azure subscription or GPU?','All assessed activities use synthetic fixtures. A site tabletop does not demonstrate hardware performance, access enforcement or disconnected readiness.'],['Why does the example say HOLD?','It contains deliberate failures. Check the individual case and the rule that fired. Fix the cause, not the threshold.'],['Why are there two different model paths?','The connected-model prompt-agent path and native knowledge path have different constraints. Do not assume all controls compose. Use the Security configuration check.'],['What gets saved?','Only lesson completion IDs in this browser when storage permits. File URLs may have separate storage. Use a downloaded worksheet for durable evidence. External references open only by choice.'],['How do I reset?','Use Reset below to clear this edition’s completion IDs only. Remove any downloaded worksheets separately.'],['The terminal cannot find the script','Open the folder containing index.html. Check Python version and the current working directory. Use the supplied files together, not an isolated script.']])fold(main,q,a);
  const reset=el(main,'button','Reset progress');reset.onclick=()=>{done.clear();try{localStorage.removeItem(store);}catch{persistent=false;}reset.textContent='Progress cleared';};}
const pages={portfolio:portfolioReview,finops,capstone,portal,calibrate,hub,workshop:library,bank,plan,guide,ignite,facilitate,faq};
function render(scroll=true){
  const [id,code]=location.hash.slice(1).split('/');main.replaceChildren();
  const t=Object.hasOwn(routes,id)?routes[id]:null;
  if(id==='case')clinic(code);else if(t){const index=t.labs.findIndex(l=>l.code===code);if(index<0)trackPage(id,t);else lesson(id,t,index);}
  else if(Object.hasOwn(pages,id))pages[id]();else hub();
  document.title=main.querySelector('h1').textContent+' | Foundry Operations';
  document.querySelectorAll('header nav a').forEach(a=>{if(a.hash==='#'+(id||'hub'))a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});
  if(scroll){main.focus({preventScroll:true});window.scrollTo(0,0);}
}
document.querySelector('.skip').onclick=e=>{e.preventDefault();main.focus();};
window.addEventListener('hashchange',()=>render());render(false);





