'use strict';
const main = document.querySelector('main');
const titles=['Foundry Economics & Optimization','Foundry Security & Governance','Foundry Quality & Reliability','Foundry Local and Foundry Local on Azure Local'];
const keys = 'ESQL';
const questions = ['Can volume double within budget?', 'Who can read a case or take action?', 'Should the next version ship?', 'Where may the note be processed?'];
const store = 'meridian.workshops.v1';
let done = new Set(), persistent = true;
try { done = new Set(JSON.parse(localStorage.getItem(store) || '[]')); }
catch { persistent = false; }
const official = ['learn.microsoft.com','github.com','news.microsoft.com'];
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
  const grid=box(main,'grid');
  tracks.forEach((t,i)=>{
    const c=box(grid,'card'); label(c,`Track 0${i+1} / ${keys[i]}`);
    head(c,t.title); el(c,'strong',questions[i]);choices(c,t.id);p(c,'Full banking track: '+t.goal);
    progress(c,t); const row=box(c,'row'); link(row,'Explore '+t.id+' →','#'+t.id,'action');
    link(row,'First lab','#'+t.id+'/'+t.labs[0].code);
  });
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
  p(section,'Keep the full package together. Open the notebook in VS Code with a Python kernel, run the worked controls, then complete the graded exercises.');
  const row=box(section,'row');
  ['economics','security','quality','local','foundry'].forEach((key,i)=>{
    if(!track || track===key || (track==='quality' && i===4)){
      const name=`0${i+1}-${key}.ipynb`;
      const item=box(row);
      link(item,i===4?'05 · Optional Azure rehearsal':name,`notebooks/${name}`).download=name;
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
  const hero=box(main,'hero'), left=box(hero);
  intro('Microsoft Foundry / Financial services','Foundry Operations Deep Dives','Start on the trading floor, at a clearing site or with a research desk. Compare costs, govern access, evaluate answers and decide where inference runs.',left);
  link(left,'Browse 16 use cases →','#workshop','action'); link(left,'Plan your session','#plan');
  const slip=box(hero,'slip'); label(slip,'Capital markets / 20 min each'); head(slip,'Choose a desk');
  for(const key of ['surveillance','barrier','margin','clearing'])link(box(slip,'row'),practice[key][1].split(' · ')[1],'#case/'+key);
  const picks=box(main,'row');head(picks,'Choose a workshop');link(picks,'Try the decision board →','#capstone'); cards(); notebooks(main);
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
  link(main,'First: score four unseen answers before any tests or replay →','#calibrate','action');
  p(main,'Write down your independent votes for Q04 before revealing the comparison. If you have already seen the scores, use the panel only for practice.');
  list(main,['Open this folder in VS Code. Use a terminal at the same level as index.html. Confirm Python 3.11 or newer. On Windows, substitute py -3 for python if necessary.','Run the checks below. Stop if tests fail. Check your working directory and keep the supplied files together.','Read the three synthetic notes. Use only their case IDs in your record. No customer inputs, credentials or live transactions.','Choose a track. Read the expected gate first, run the commands, then change one assumption and compare. Record a hold when evidence is missing.']);
  el(main,'pre','python --version\npython -B -m unittest discover');
  p(main,'Expect passing unit tests. Compare your written votes with the judge during Q04.');
  link(main,'Practice scoring the case file','#bank'); head(main,'Find a lab');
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
  intro(`${id} / synthetic replay`,t.title,'Choose a standalone industry case or follow the full banking sequence.');choices(main,id);notebooks(main,id==='pilot'?'economics':id);head(main,'Banking · card disputes');p(main,t.goal);progress(main,t);
  el(main,'strong','For: '+t.audience);p(main,'Before you start: '+t.prereq); link(main,'Readiness check','#guide');
  const callout=box(main,'callout'); label(callout,'Ignite 2026 · announcement, not entitlement'); p(callout,t.ignite);ref(callout,'Book of News',t.source);
  if(id==='quality'){p(main,'Vote independently before starting Q01. Keep your four votes for calibration in Q04.');const choices=box(main,'row');link(choices,'Blind scoring challenge →','#calibrate','action');link(choices,'Q+ · Foundry dataset evaluation','#portal');} head(main,'Lab sequence');const nav=box(main,'list lessons');t.labs.forEach(l=>lessonLink(nav,id,l));
  if(id==='quality')link(main,'Advanced recovery runbooks · outside core time','recovery.md');
  head(main,'Deliver your decision');link(main,'Download the evidence worksheet','decision.md').download='decision.md';
}
function lesson(id,t,index){
  const l=t.labs[index], layout=box(main,'layout'),aside=el(layout,'aside'),a=el(layout,'article');
  link(aside,t.title,'#'+id);progress(aside,t);
  t.labs.forEach(item=>{const node=lessonLink(aside,id,item);if(l===item)node.setAttribute('aria-current','page');});
  link(a,'← '+t.title,'#'+id);intro(`${l.code} / ${l.minutes} min / replay or tabletop`,l.title,l.why,a);
  if(id==='quality' && index===0)link(a,'Vote before reading the answer key →','#calibrate','action');
  fold(a,'Before you start',t.prereq);head(a,'Steps');list(a,l.steps);
  head(a,'Workbench');el(a,'pre',l.command);head(a,'Validate');el(a,'p','Compare all step outputs, including separate commands, not just the workbench.','muted');p(a,l.expect);
  const change=box(a,'callout');label(change,'Change one variable');p(change,l.challenge);
  head(a,'Pass or hold');p(a,l.gate);link(a,'Download decision worksheet','decision.md').download='decision.md';
  fold(a,'Worked answer · reveal after comparing',l.answer);
  bestPractice(a,lessonAdvice[l.code]);
  fold(a,'Facilitator runbook & cleanup','Ask the reviewer to reproduce the result without reading the solution. If output differs, compare the case ID, input variant and unit before scoring. Re-run the unchanged baseline from the project root. Use a fresh copy for edits. Remove temporary copies; no cloud resources are created by the replay.');
  head(a,'References');const refs=el(a,'ul'); l.refs.forEach(([name,url])=>ref(el(refs,'li'),name,url));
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
const pages={capstone,portal,calibrate,hub,workshop:library,bank,plan,guide,ignite,facilitate,faq};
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





