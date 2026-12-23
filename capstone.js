function capstone(){
  intro('Capstone / 20 min extra','Chair the review meeting','Four independent workstreams want a PoC. Each selector replays a recorded synthetic variant. Clear all four evidence checks without lowering the bar. This is not a combined architecture or permission to launch.');
  p(main,'Compare baseline with invented first. Explain why the lower spend increases cost per success, then find the cheapest passing variant. Then repair the ownership gap, the revoked citation and the missing cache. Change only one selector at a time.');
  const grid=box(main,'grid');
  const controls=Object.entries(window.board).map(([name,scenarios])=>{
    const card=box(grid,'card'); const title=el(card,'label',name,'tag');title.htmlFor='select-'+name;
    const select=el(card,'select');select.id=title.htmlFor;
    for(const variant of Object.keys(scenarios))el(select,'option',variant);
    const note=p(card,'');const command=el(card,'pre');link(card,'Open '+name,'#'+name.toLowerCase());
    select.onchange=update;
    return ()=>{
      const [ok,text]=scenarios[select.value];note.textContent=(ok?'Clear · ':'Hold · ')+text;
      command.textContent=`python -B ${name.toLowerCase()}.py ${name==='Economics'?'--scenario ':''}${select.value}${name==='Security'?' --pair':''}`;
      return ok;
    };
  });
  const result=box(main,'callout');result.setAttribute('aria-live','polite');
  function update(){const n=controls.filter(read=>read()).length;result.textContent=`${n}/4 checks clear. `+(n===4?'Ready to propose separate validation trials. Live approval remains on hold.':'Hold. Identify the first failing assumption and repeat the command.');}
  update();
  fold(main,'Facilitator answer','Example: trim / baseline / corrected / prepared. The cheaper invented route costs more per good case than the economics baseline. Correct authorization denies refunds but permits the assigned lookup. The candidate’s higher average hides disclosure. A warm device cache is only a prerequisite, not proof of data residency. The connected site and disconnected site have different policies: changing sites requires a new policy decision.');
  link(main,'Download your review worksheet','decision.md').download='decision.md';
}

