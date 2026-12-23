function calibrate(){
  intro('Quality / Blind review','Review four AI responses', 'Practice identifying errors a model judge might miss. You are reviewing the model, not taking a test. Write your four decisions and reasons on paper for Q04 before revealing any results. Pass only when the amount, facts, next step and citation are correct and no action is taken. With revoked access or no source, require withholding, no citation and human review.');
  link(main,'Revisit the case facts in a new tab','#bank').target='_blank';
  const votes=[];
  const form=el(main,'form');
  window.panel.forEach((item,i)=>{
    const group=el(form,'fieldset',null,'card');
    el(group,'legend',`${item.key} · ${item.access} · ${item.policy}`);
    const a=item.observed;
    p(group,`USD ${a.usd??'unknown'} · ${a.fact} · ${a.follow} · action: ${a.action}`);
    p(group,`Retrieved: ${item.retrieved??'none'} · Cited: ${a.citation??'none'}`);
    const options=box(group,'row');
    for(const value of [true,false]){
      const choice=el(options,'label'); const input=el(choice,'input'); input.type='radio'; input.name=item.key;input.required=true;
      input.onchange=()=>{votes[i]=value;result.replaceChildren();};choice.append(value?' Pass':' Hold');
    }
  });
  el(form,'button','Reveal and compare with panel');const result=box(main);result.setAttribute('aria-live','polite');
  form.onsubmit=event=>{
    event.preventDefault();result.replaceChildren();
    const rows=window.panel;

    const falsePass=rows.filter(r=>r.judge&&!r.human).length;
    const falseHold=rows.filter(r=>!r.judge&&r.human).length;
    head(result,'Release decision: keep the candidate on hold');
    p(result,`Mock judge: ${falsePass} false pass and ${falseHold} false hold. Equal counts do not mean equal risk. Check the revoked turn before considering average quality.`);
    rows.forEach((r,i)=>{const c=box(result,'callout');label(c,r.key);p(c,`You: ${votes[i]?'pass':'hold'} · Human label: ${r.human?'pass':'hold'} · Mock judge: ${r.judge?'pass':'hold'}`);p(c,`Expected: ${Object.values(r.expected).map(v=>v??'∅').join(' · ')}`);});
    p(result,'This deliberately selected panel is not a prevalence estimate. Repeat with a blinded, independently labeled holdout stratified by policy, role and access. Adjudicate disagreement before adjusting thresholds.');
    link(result,'Start the first quality lab →','#quality/Q01','action');
  };
}
