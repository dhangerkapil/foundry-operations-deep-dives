const reviewChoices = new Map();
function capstone(){
  intro('Decision board · 20 min extra · Browser only','Chair the review meeting','Four teams want a trial. Find the change that makes each proposal defensible. Leave with a decision brief your reviewer can reproduce. These are independent synthetic replays, not a combined deployment.');
  link(main,'Doing blind calibration? Review four AI responses first →','#calibrate');
  list(main,['Predict · 3 min. Would you accept a lower bill if one case failed? Write down one condition that would stop each team.','Investigate · 12 min. Change one selector at a time. Compare invented with baseline, then find a cheaper passing route. Keep the local workload on the same physical device. Try a regression after each repair.','Hand off · 5 min. Download a hold and a revised brief. Swap with a partner. Reproduce a result from the extracted kit or use the same selector. Explain what the replay cannot prove.']);
  const policy={
    Economics:['invented','FinOps lead','E03','Compare cost per correct, on-time case. A zero denominator is not free service.','Return to the last approved route if useful work falls. Reprice identical cases, including retries.'],
    Security:['ownerless','Access reviewer','S04','A stopped service with zero writes is not enough. Demonstrate the allowed read and the denied refund together.','Suspend access on a missing approval or unexpected write. Recheck owner, network and both permissions.'],
    Quality:['candidate','Model risk reviewer','Q06','Inspect the failed keys, not just the average. For D03-reviewer-2, check whether any evidence survives revocation.','Withhold the draft and route to human review on disclosure. Replay the full frozen panel before reopening.'],
    Local:['cold','Site operator','L02','A site cannot substitute for a physical device. Record the boundary before comparing readiness.','Use the manual queue if offline prerequisites fail. Repeat startup without network and inspect delayed exports.']
  };
  const result=box(main,'callout');result.setAttribute('aria-live','polite');
  const grid=box(main,'grid reviewGrid');
  const controls=Object.entries(window.board).map(([name,scenarios])=>{
    const [start,owner,lesson,question,recovery]=policy[name];
    const card=box(grid,'card');const title=el(card,'label',name,'tag');title.htmlFor='select-'+name;
    const select=el(card,'select');select.id=title.htmlFor;
    for(const variant of Object.keys(scenarios))el(select,'option',variant);
    select.value=reviewChoices.get(name) || start;
    const note=p(card,'');const before=el(card,'div',null,'muted');
    p(card,question);const command=el(card,'pre');
    fold(card,owner+' · stop and recover',recovery);
    link(card,'Investigate in '+lesson+' →','#'+name.toLowerCase()+'/'+lesson);
    select.onchange=update;
    return ()=>{
      const variant=select.value;reviewChoices.set(name,variant);
      const [ok,text]=scenarios[variant];
      const moved=name==='Local' && !['cold','prepared'].includes(variant);
      const clear=ok && !moved;
      note.textContent=(clear?'Clear · ':moved?'Hold · different boundary or connectivity · ':'Hold · ')+text;
      before.textContent=`Opening case · ${start}: ${scenarios[start][1]}`;
      before.hidden=start===variant;
      const replay=v=>`python -B ${name.toLowerCase()}.py ${name==='Economics'?'--scenario ':''}${v}${name==='Security'?' --pair':''}`;
      command.textContent=replay(variant);
      return {name,clear,brief:[`## ${name} · ${owner} · ${lesson}`,before.textContent,replay(start),`Selected · ${variant}: ${note.textContent}`,command.textContent,question,recovery].join('\n\n')};
    };
  });
  function update(){
    const rows=controls.map(read=>read());const held=rows.filter(r=>!r.clear).map(r=>r.name);
    result.textContent=held.length?'Hold · investigate '+held.join(', '):'Propose separate validation trials. Live approval remains on hold.';
    return rows;
  }
  update();window.onpageshow=()=>setTimeout(()=>{if(grid.isConnected)update();},0);
  head(main,'Hand over the evidence');
  p(main,'Selections survive visits to lessons in this tab, not a page reload. Save before leaving. The brief contains only the replay evidence and suggested roles. Add your own rationale in the local copy.');
  const actions=box(main,'row');
  el(actions,'button','Download decision brief').onclick=()=>{
    const rows=update();
    const text=['# Trial decision brief · synthetic replay',new Date().toISOString(),result.textContent,'Independent proposals only. No live approval. Local scope: offline physical device. Run commands from the extracted kit with Python 3.11+.',...rows.map(r=>r.brief),'## Reviewer handoff','Prediction and decisive difference: ___\n\nIndependent replay result: ___\n\nNext test, owner and review date: ___'].join('\n\n');
    const url=URL.createObjectURL(new Blob([text],{type:'text/markdown;charset=utf-8'}));
    const save=document.createElement('a');save.href=url;save.download='trial-decision.md';save.click();
    setTimeout(()=>URL.revokeObjectURL(url),10000);
  };
  el(actions,'button','Restore opening cases').onclick=()=>{reviewChoices.clear();render();};
  fold(main,'Worked comparison · after your replay','Try trim / baseline / corrected / prepared. Invented spends $0.011000 instead of $0.012600 but costs $0.005500 instead of $0.004200 per success. Trim delivers all three at $0.003400 each. A safe service allows the assigned read but denies refunds. The candidate judge accepts a revoked citation; corrected withholds it. A prepared device still needs a real offline test. Even a ready site needs a different policy decision.');
  link(main,'Check Python setup','#guide');
}

