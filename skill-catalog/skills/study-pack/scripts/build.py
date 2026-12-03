"""Build self-contained study artifacts from a reviewed study-data JSON file."""
import argparse
import html
import json
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument('data', type=Path)
p.add_argument('--output', required=True, type=Path)
p.add_argument('--mode', choices=['notes', 'flashcards', 'exam', 'all'], required=True)
a = p.parse_args()
data = json.loads(a.data.read_text(encoding='utf-8-sig'))
for key in ('packId', 'title', 'sources', 'sections', 'cards', 'questions'):
    if key not in data:
        raise ValueError('Missing ' + key)
for group in ('sources', 'sections', 'cards', 'questions'):
    ids = [item['id'] for item in data[group]]
    if len(ids) != len(set(ids)):
        raise ValueError('Duplicate ID in ' + group)
sources = {s['id'] for s in data['sources']}
sections = {s['id'] for s in data['sections']}
for group in ('sections', 'cards', 'questions'):
    for item in data[group]:
        if item['source'] not in sources or (group != 'sections' and item['section'] not in sections):
            raise ValueError('Invalid source or section reference: ' + item['id'])
for q in data['questions']:
    if q['type'] not in ('choice', 'short'):
        raise ValueError('Unsupported question type')
    if q['type'] == 'choice' and (not isinstance(q['answer'], int) or not 0 <= q['answer'] < len(q['options'])):
        raise ValueError('Invalid choice answer')
a.output.mkdir(parents=True, exist_ok=True)
encoded = json.dumps(data, ensure_ascii=False).replace('<', '\\u003c')
template = r'''<!doctype html>
<html lang="LANG"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>TITLE — MODE</title>
<style>
:root{font:17px/1.55 system-ui,sans-serif;color:#1a3434;background:#f5f2e9}body{max-width:960px;margin:auto;padding:2rem}header{border-bottom:2px solid #1b625a;margin-bottom:2rem}h1,h2{line-height:1.15}h1{font-size:clamp(2rem,5vw,3.5rem)}h2{margin-top:2rem}a{color:#075d54}button,.file{font:inherit;background:#175d54;color:white;border:0;border-radius:.4rem;padding:.6rem 1rem;margin:.3rem .3rem .3rem 0;cursor:pointer}button.secondary,.file{background:#dce8df;color:#173b37}article,.card,.question{background:white;border:1px solid #d5dfd8;border-radius:.7rem;padding:1.25rem;margin:1rem 0}small,.muted{color:#536e69}label{display:block;margin:.5rem 0}textarea{width:100%;min-height:5rem}input[type=number]{width:5rem}nav a{display:inline-block;margin-right:1rem}pre{white-space:pre-wrap}details{margin-top:1rem}.result{border-left:4px solid #bf7835;padding-left:1rem}button:focus-visible,a:focus-visible,input:focus-visible{outline:3px solid #d88938} @media print{button,.file{display:none}}
</style><header><p>STUDY / MODE</p><h1 id="title"></h1><p class="muted">Independent offline study artifact</p></header><main id="app"></main><details><summary>Source index</summary><div id="sources"></div></details><footer><hr><button id="export" class="secondary">Export progress</button><label class="file">Restore progress <input id="restore" type="file" accept="application/json"></label><span id="message" role="status"></span></footer>
<script id="data" type="application/json">DATA</script><script>
const d=JSON.parse(document.getElementById('data').textContent), mode='MODE', key='study-pack:'+d.packId+':'+mode;
const el=(id)=>document.getElementById(id), esc=(x)=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let state={};try{state=JSON.parse(localStorage.getItem(key)||'{}')}catch(e){};function save(){try{localStorage.setItem(key,JSON.stringify(state))}catch(e){el('message').textContent='Browser storage unavailable; export progress.'}}
function download(name,content,type){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([content],{type}));a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)}
el('title').textContent=d.title;el('sources').innerHTML=d.sources.map(s=>`<article id="source-${esc(s.id)}"><strong>${esc(s.id)} · ${esc(s.title)}</strong><p>${esc(s.location)} ${s.verified===false?'(location unverified)':''}</p><p>${esc(s.excerpt||'')}</p><p>${esc(s.path||s.url||'Source supplied in chat')}</p></article>`).join('');
const cite=(id)=>`<a href="#source-${esc(id)}">[${esc(id)}]</a>`, sec=(id)=>d.sections.find(s=>s.id===id)?.title||id;
el('export').onclick=()=>download(d.packId+'-'+mode+'-progress.json',JSON.stringify({format:'study-pack-progress-v1',packId:d.packId,mode,state},null,2),'application/json');
el('restore').onchange=async e=>{try{const v=JSON.parse(await e.target.files[0].text());if(v.format!=='study-pack-progress-v1'||v.packId!==d.packId||v.mode!==mode||!v.state||typeof v.state!=='object')throw Error();state=v.state;save();render();el('message').textContent='Progress restored.'}catch(err){el('message').textContent='Invalid or incompatible progress file.'}};
function notes(){el('app').innerHTML=`<nav aria-label="Contents">${d.sections.map(s=>`<a href="#section-${esc(s.id)}">${esc(s.title)}</a>`).join('')}</nav><h2>Key takeaways</h2><ul>${d.sections.map(s=>`<li>${esc(s.summary)} ${cite(s.source)}</li>`).join('')}</ul>`+d.sections.map(s=>`<article id="section-${esc(s.id)}"><h2>${esc(s.title)}</h2><p>${esc(s.explanation)} ${cite(s.source)}</p>${s.example?`<h3>Worked example</h3><p>${esc(s.example)} ${cite(s.source)}</p>`:''}${s.formula?`<h3>Formula</h3><p>${esc(s.formula)} ${cite(s.source)}</p>`:''}${s.table?`<h3>Table</h3><pre>${esc(s.table)}</pre>`:''}</article>`).join('')}
let index=0,flipped=false,review=false;
function cards(){state.cards=state.cards||{};let list=d.cards.filter(c=>!review||state.cards[c.id]==='review');if(index>=list.length)index=0;let c=list[index];el('app').innerHTML=`<h2>Flashcards</h2><p>${review?'Review again':'All cards'} · ${c?index+1:0} / ${list.length}</p>${c?`<div class="card"><p>${esc(flipped?c.answer:c.question)}</p>${flipped?cite(c.source):''}</div><button id="flip">${flipped?'Show question':'Show answer'}</button><button id="known" class="secondary">Remembered</button><button id="again" class="secondary">Review again</button><button id="next" class="secondary">Next</button>`:'<p>No cards in this set.</p>'}<p><button id="filter" class="secondary">${review?'Show all':'Practice review cards'}</button><button id="anki" class="secondary">Export Anki TSV</button></p>`;if(c){el('flip').onclick=()=>{flipped=!flipped;cards()};for(const [id,val] of [['known','known'],['again','review']])el(id).onclick=()=>{state.cards[c.id]=val;save();flipped=false;if(!review)index++;cards()};el('next').onclick=()=>{index++;flipped=false;cards()}}el('filter').onclick=()=>{review=!review;index=0;flipped=false;cards()};el('anki').onclick=()=>download('flashcards.tsv',d.cards.map(c=>[c.question,c.answer+' ['+c.source+']'].map(x=>x.replace(/[\t\r\n]+/g,' ')).join('\t')).join('\n'),'text/tab-separated-values')}
function exam(){state.answers=state.answers||{};state.submitted=!!state.submitted;let qs=d.questions.filter(q=>!state.retry||state.retry.includes(q.id));let scored=qs.filter(q=>q.type==='choice'),correct=scored.filter(q=>Number(state.answers[q.id])===q.answer&&state.answers[q.id]!==undefined);el('app').innerHTML=`<h2>Practice exam</h2><p>Time: ${esc(d.durationMinutes||'Untimed')} ${d.durationMinutes?'minutes':''} <span id="clock"></span></p>${!state.started?'<button id="start">Start exam</button>':''}`+qs.map((q,i)=>`<section class="question"><h3>${i+1}. ${esc(q.question)}</h3>${q.type==='choice'?q.options.map((o,n)=>`<label><input type="radio" name="${esc(q.id)}" value="${n}" ${String(state.answers[q.id])===String(n)?'checked':''} ${state.submitted?'disabled':''}> ${esc(o)}</label>`).join(''):`<label>Your answer<textarea data-id="${esc(q.id)}" ${state.submitted?'disabled':''}>${esc(state.answers[q.id]||'')}</textarea></label>`}${state.submitted?`<div class="result"><p>${q.type==='choice'?(state.answers[q.id]!==undefined&&Number(state.answers[q.id])===q.answer?'Correct':'Incorrect or unanswered')+': '+esc(q.options[q.answer]):'Reference answer: '+esc(q.answer)}</p>${q.points?'<p>Scoring points: '+q.points.map(esc).join('; ')+'</p>':''}<p>${esc(q.explanation)} ${cite(q.source)}</p><p>Review section: ${esc(sec(q.section))}</p></div>`:''}</section>`).join('')+(state.submitted?`<p>Objective score: ${correct.length} / ${scored.length}. Short answers require self-assessment.</p><button id="retry">Redo incorrect objective questions</button><button id="reset" class="secondary">Restart all</button>`:'<button id="submit">Submit exam</button>');
if(el('start'))el('start').onclick=()=>{state.started=Date.now();save();exam()};document.querySelectorAll('input[type=radio]').forEach(x=>x.onchange=()=>{state.answers[x.name]=x.value;save()});document.querySelectorAll('textarea').forEach(x=>x.oninput=()=>{state.answers[x.dataset.id]=x.value;save()});if(el('submit'))el('submit').onclick=()=>{state.submitted=true;save();exam()};if(el('retry'))el('retry').onclick=()=>{let wrong=scored.filter(q=>state.answers[q.id]===undefined||Number(state.answers[q.id])!==q.answer).map(q=>q.id);if(!wrong.length){el('message').textContent='No incorrect objective questions to redo.';return}state.retry=wrong;state.answers={};state.submitted=false;state.started=Date.now();save();exam()};if(el('reset'))el('reset').onclick=()=>{state={};save();exam()};if(state.started&&!state.submitted&&d.durationMinutes){let remaining=Math.max(0,Math.ceil((state.started+d.durationMinutes*60000-Date.now())/1000));el('clock').textContent='· '+Math.floor(remaining/60)+':'+String(remaining%60).padStart(2,'0')+' remaining';if(!remaining){state.submitted=true;save();exam()}}}
function render(){if(mode==='notes')notes();else if(mode==='flashcards')cards();else exam()}render();setInterval(()=>{if(mode==='exam'&&state.started&&!state.submitted&&d.durationMinutes){let remaining=Math.max(0,Math.ceil((state.started+d.durationMinutes*60000-Date.now())/1000));let clock=el('clock');if(clock)clock.textContent='· '+Math.floor(remaining/60)+':'+String(remaining%60).padStart(2,'0')+' remaining';if(!remaining){state.submitted=true;save();exam()}}},1000);
</script></html>'''
for mode in (['notes', 'flashcards', 'exam'] if a.mode == 'all' else [a.mode]):
    page = template.replace('LANG', html.escape(data.get('language', 'en'), quote=True)).replace('TITLE', html.escape(data['title'])).replace('MODE', mode).replace('DATA', encoded)
    (a.output / (mode + '.html')).write_text(page, encoding='utf-8')
