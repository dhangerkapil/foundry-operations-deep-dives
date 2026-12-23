const assert = require('node:assert/strict');
const {spawnSync} = require('node:child_process');
global.window = {tracks: []};
const expected = {economics:240, security:240, quality:240, local:180};
const checked = new Set();
function official(url) {
  const u = new URL(url);
  assert.ok(u.protocol==='https:' && ['learn.microsoft.com','github.com','news.microsoft.com'].includes(u.host),url);
}
for(const [id,total] of Object.entries(expected)) {
  require(`./tracks/${id}.js`);
  const t=window.tracks.at(-1);
  assert.equal(t.id,id);
  for(const k of ['audience','goal','prereq','ignite','title'])assert.ok(t[k]?.trim(),k);
  official(t.source);assert.match(t.ignite,/2026/);
  const sum = labs=>labs.reduce((n,l)=>n+l.minutes,0);
  assert.equal(sum(t.labs),total);
  if(id==='economics')assert.equal(sum(t.labs.filter(l=>l.pilot)),180);
  for(const lab of t.labs){
    for(const k of ['title','why','command','expect','challenge','gate','answer'])assert.ok(lab[k]?.trim(),k);
    assert.ok(lab.steps.length>=2 && lab.steps.every(s=>s.trim()));
    assert.ok(lab.minutes>0 && lab.refs.length);
    lab.refs.forEach(([name,url])=>{assert.ok(name);official(url);});
    if(checked.has(lab.command))continue;
    assert.match(lab.command,/^python (?:-B )?(?:(?:economics|security|quality|local)\.py(?: [\w-]+)*|-m unittest -v test_(?:quality|local))$/);
    const result=spawnSync('python',['-B',...lab.command.split(' ').slice(1)],{encoding:'utf8'});
    assert.equal(result.status,0,lab.command+' '+result.stderr);
    checked.add(lab.command);
  }
  console.log(id,t.labs.length,'labs',total,'minutes');
}
console.log(checked.size,'distinct workbench commands succeeded');
const cases = require('node:vm').runInNewContext(require('node:fs').readFileSync('scenarios.js','utf8')+'\npractice');
assert.equal(Object.keys(cases).length,16);
const counts = new Set();
for(const track of Object.keys(expected)) {
  const group = Object.values(cases).filter(row=>row[0]===track);
  assert.equal(group.length,4);
  assert.ok(group.slice(0,2).every(row=>row[1].startsWith('Capital markets')));
  for(const [,title,rule,rounds,prompt,solution] of group) {
    assert.ok([title,rule,prompt,solution].every(x=>x.trim()));
    assert.equal(rounds.length,3);
    assert.ok(rounds.every(([claim,vote,reason])=>claim.trim() && typeof vote==='boolean' && reason.trim()));
    counts.add(rounds.filter(r=>r[1]).length);
  }
}
assert.ok(counts.size>=3);
assert.equal(Object.values(cases).filter(row=>row[1].startsWith('Capital markets')).length,9);
const adviceSource = require('node:fs').readFileSync('guidance.js','utf8');
const [topics,lessons,clinics] = require('node:vm').runInNewContext(adviceSource+'\n[guidance,lessonAdvice,clinicAdvice]');
const pad = n=>String(n).padStart(2,'0');
assert.deepEqual(Object.keys(topics).sort(),Array.from({length:44},(_,i)=>pad(i+1)));
assert.deepEqual(Object.keys(lessons).sort(),window.tracks.flatMap((t,i)=>t.labs.map((_,j)=>'ESQL'[i]+pad(j+1))).sort());
assert.deepEqual(Object.keys(clinics).sort(),Object.keys(cases).sort());
for(const [id,text] of [...Object.values(lessons),...Object.values(clinics)]){
  assert.ok(Object.hasOwn(topics,id) && text.trim());
}
for(const row of Object.values(topics))assert.ok(row.length===4 && row.every(s=>s.trim()));
assert.equal(new Set(Object.values(topics).map(row=>row[1])).size,44);
