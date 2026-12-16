"""Build self-contained offline study artifacts from a reviewed study-data JSON file.

Shared renderer for the kiword-learning-notes and kiword-learning-study-kit skills.
Interface labels are English; translate the visible strings in a workspace copy of
this script when the requested output language differs from English. The generated
HTML embeds KaTeX and its woff2 fonts, so it needs no server, external scripts or
network access and can be shared as a single file.
"""
import argparse
import base64
import html
import json
import mimetypes
import re
from pathlib import Path

VENDOR = Path(__file__).resolve().parent.parent / "vendor" / "katex"
FONT_SRC = re.compile(r'src:url\(fonts/([^)]+?)\.woff2\)[^;]*;')
GROUPS = ("sources", "sections", "cards", "questions")
NEEDS = {"notes": "sections", "flashcards": "cards", "exam": "questions", "mindmap": "mindmap"}


def katex_assets():
    """Inline katex.min.css and katex.min.js, embedding woff2 fonts as data URIs."""
    def embed(match):
        data = base64.b64encode((VENDOR / "fonts" / (match.group(1) + ".woff2")).read_bytes()).decode("ascii")
        return 'src:url(data:font/woff2;base64,' + data + ') format("woff2");'
    css = FONT_SRC.sub(embed, (VENDOR / "katex.min.css").read_text(encoding="utf-8"))
    return css, (VENDOR / "katex.min.js").read_text(encoding="utf-8")


def inline_figures(data, base):
    """Resolve figure files into data URIs so the HTML stays self-contained."""
    for section in data.get("sections", []):
        for figure in section.get("figures", []):
            source = figure.get("src")
            path = (base / source) if source else None
            if figure.get("kind") != "placeholder" and path and path.is_file():
                mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
                figure["dataUrl"] = "data:%s;base64,%s" % (mime, base64.b64encode(path.read_bytes()).decode("ascii"))


def validate(data, outputs):
    for key in ("packId", "title", "sources", "sections"):
        if not data.get(key):
            raise ValueError("Missing " + key)
    for group in GROUPS:
        ids = [item["id"] for item in data.get(group, [])]
        if len(ids) != len(set(ids)):
            raise ValueError("Duplicate ID in " + group)
    sources = {s["id"] for s in data["sources"]}
    sections = {s["id"] for s in data["sections"]}
    for group in ("sections", "cards", "questions"):
        for item in data.get(group, []):
            if item["source"] not in sources:
                raise ValueError("Invalid source reference: " + item["id"])
            if group != "sections" and item.get("section") not in sections:
                raise ValueError("Invalid section reference: " + item["id"])
    for question in data.get("questions", []):
        if question["type"] not in ("choice", "short"):
            raise ValueError("Unsupported question type: " + question["id"])
        if question["type"] == "choice" and (not isinstance(question["answer"], int) or not 0 <= question["answer"] < len(question["options"])):
            raise ValueError("Invalid choice answer: " + question["id"])
    for mode in outputs:
        if not data.get(NEEDS[mode]):
            raise ValueError("Missing " + NEEDS[mode] + " for mode " + mode)


parser = argparse.ArgumentParser()
parser.add_argument("data", type=Path)
parser.add_argument("--output", required=True, type=Path)
parser.add_argument("--mode", choices=("notes", "flashcards", "exam", "mindmap", "study"), required=True)
args = parser.parse_args()

data = json.loads(args.data.read_text(encoding="utf-8-sig"))
outputs = ("flashcards", "exam", "mindmap") if args.mode == "study" else (args.mode,)
validate(data, outputs)
inline_figures(data, args.data.resolve().parent)
katex_css, katex_js = katex_assets()
encoded = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")

template = r'''<!doctype html>
<html lang="__LANG__"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>__TITLE__ - __MODE__</title>
<style>__KATEX_CSS__</style>
<style>
:root{--ink:#123c38;--accent:#1b625a;--accent2:#bf7835;--line:#d7e0d8;--soft:#eef3ee;--paper:#f4f1e8}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:#1a3434;font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
header,main,footer{max-width:900px;margin:auto;padding:1.4rem}
header{border-bottom:3px solid var(--accent);margin-bottom:1.4rem}
header .kicker{letter-spacing:.16em;text-transform:uppercase;font-size:.7rem;color:var(--accent2);margin:0 0 .35rem}
h1{font-size:clamp(1.8rem,4.5vw,2.9rem);line-height:1.12;margin:.1rem 0 .4rem}
h2{margin:2rem 0 .6rem;line-height:1.2}
h3{margin:1.1rem 0 .4rem}
a{color:#0a635a}
nav a{display:inline-block;margin:0 1rem .4rem 0;font-size:.95rem}
article,.card,.question,.takeaways{background:#fff;border:1px solid var(--line);border-radius:.8rem;padding:1.3rem 1.4rem;margin:1rem 0}
.takeaways h2{margin-top:0}
.callout{background:var(--soft);border-left:5px solid var(--accent);border-radius:.5rem;padding:.6rem 1rem;margin:1rem 0}
.callout h3{margin-top:.15rem}
.formula{background:var(--soft);border-radius:.5rem;padding:.8rem 1rem;margin:.8rem 0;overflow-x:auto;text-align:center}
.formula-caption{font-size:.85rem;margin:.25rem 0 0;text-align:center}
figure{margin:1rem 0}
.table-figure{overflow-x:auto}
.table-figure figcaption{font-size:.85rem;color:#53706a;margin-bottom:.35rem}
table{border-collapse:collapse;width:100%;font-size:.95rem}
th,td{border:1px solid var(--line);padding:.5rem .7rem;text-align:left;vertical-align:top}
thead th{background:var(--soft)}
tbody tr:nth-child(even){background:#fafcf9}
.figure{text-align:center}
.figure img{max-width:100%;border:1px solid var(--line);border-radius:.6rem}
.figure figcaption{font-size:.85rem;color:#53706a;margin-top:.4rem}
.placeholder .ph{border:2px dashed var(--line);border-radius:.6rem;padding:2rem 1rem;color:#7c928c;background:repeating-linear-gradient(45deg,#fbfdfb,#fbfdfb 10px,#f3f7f3 10px,#f3f7f3 20px)}
button,.file{font:inherit;background:var(--accent);color:#fff;border:0;border-radius:.45rem;padding:.55rem 1rem;margin:.3rem .35rem .3rem 0;cursor:pointer}
button.secondary,.file{background:var(--soft);color:#173b37}
button:focus-visible,a:focus-visible,input:focus-visible,summary:focus-visible{outline:3px solid #d88938}
small,.muted{color:#53706a}
label{display:block;margin:.55rem 0}
textarea{width:100%;min-height:5rem;font:inherit}
.result{border-left:4px solid var(--accent2);padding:.1rem 0 .1rem 1rem;margin-top:.7rem}
ul.tree,ul.tree ul{list-style:none;padding-left:1.2rem}
ul.tree li{margin:.25rem 0}
ul.tree>li>span,ul.tree>li>details>summary{font-weight:600}
details>summary{cursor:pointer;color:var(--accent)}
.msg{font-size:.85rem;color:#53706a}
@media print{button,.file{display:none}body{background:#fff}}
</style>
<header><p class="kicker">Kiword Listen - Study</p><h1 id="title"></h1><p class="muted" id="subtitle"></p></header>
<main id="app"></main>
<footer><div id="tools"></div><p id="message" class="msg" role="status"></p></footer>
<script id="data" type="application/json">__DATA__</script>
<script>__KATEX_JS__</script>
<script>
const d=JSON.parse(document.getElementById('data').textContent),mode='__MODE__',key='study:'+(d.packId||'')+':'+mode;
const el=id=>document.getElementById(id);
const esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function rich(t){if(t==null)return'';const s=String(t),re=/\$\$([^$]+)\$\$|\$([^$]+)\$/g;let out='',last=0,m;while((m=re.exec(s))){out+=esc(s.slice(last,m.index));out+='<span class="math" data-tex="'+esc(m[1]!==undefined?m[1]:m[2])+'" data-display="'+(m[1]!==undefined?'1':'0')+'"></span>';last=re.lastIndex}return out+esc(s.slice(last))}
const cite=id=>'<a href="#source-'+esc(id)+'">['+esc(id)+']</a>';
const secTitle=id=>(d.sections||[]).find(s=>s.id===id)?.title||id;
let state={};try{state=JSON.parse(localStorage.getItem(key)||'{}')}catch(e){}
function save(){try{localStorage.setItem(key,JSON.stringify(state))}catch(e){el('message').textContent='Browser storage unavailable; export progress.'}}
function download(name,content,type){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([content],{type}));a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)}
function renderMath(){if(typeof katex==='undefined')return;document.querySelectorAll('[data-tex]').forEach(e=>{try{katex.render(e.getAttribute('data-tex'),e,{throwOnError:false,displayMode:e.getAttribute('data-display')==='1'})}catch(err){e.textContent=e.getAttribute('data-tex')}})}
function sources(){return '<details id="source-index"><summary>Source index</summary>'+ (d.sources||[]).map(s=>'<article id="source-'+esc(s.id)+'"><strong>'+esc(s.id)+' · '+esc(s.title)+'</strong><p class="muted">'+esc(s.location||'')+(s.verified===false?' (location unverified)':'')+'</p>'+(s.excerpt?'<p>'+esc(s.excerpt)+'</p>':'')+'<p class="muted">'+esc(s.path||s.url||'Source supplied in chat')+'</p></article>').join('')+'</details>'}
function figure(f){const cap=f.caption?'<figcaption>'+esc(f.caption)+'</figcaption>':'';return f.dataUrl?'<figure class="figure"><img src="'+f.dataUrl+'" alt="'+esc(f.alt||f.caption||'Illustration')+'">'+cap+'</figure>':'<figure class="figure placeholder"><div class="ph">'+esc(f.alt||'Illustration placeholder')+'</div>'+cap+'</figure>'}
function table(t){return '<figure class="table-figure">'+(t.caption?'<figcaption>'+esc(t.caption)+'</figcaption>':'')+'<table><thead><tr>'+t.columns.map(c=>'<th>'+rich(c)+'</th>').join('')+'</tr></thead><tbody>'+t.rows.map(r=>'<tr>'+r.map(c=>'<td>'+rich(c)+'</td>').join('')+'</tr>').join('')+'</tbody></table></figure>'}
function notes(){const secs=d.sections||[];el('app').innerHTML='<nav aria-label="Contents">'+secs.map(s=>'<a href="#section-'+esc(s.id)+'">'+esc(s.title)+'</a>').join('')+'</nav><section class="takeaways"><h2>Key takeaways</h2><ul>'+secs.map(s=>'<li>'+rich(s.summary||s.title)+' '+cite(s.source)+'</li>').join('')+'</ul></section>'+secs.map(s=>'<article id="section-'+esc(s.id)+'"><h2>'+esc(s.title)+'</h2><p>'+rich(s.explanation)+' '+cite(s.source)+'</p>'+(s.highlights&&s.highlights.length?'<aside class="callout"><h3>Key points</h3><ul>'+s.highlights.map(h=>'<li>'+rich(h)+'</li>').join('')+'</ul></aside>':'')+(s.formulas||[]).map(f=>'<div class="formula" data-tex="'+esc(f.tex)+'" data-display="1"></div>'+(f.caption?'<p class="formula-caption">'+rich(f.caption)+'</p>':'')).join('')+(s.table?table(s.table):'')+(s.example?'<h3>Worked example</h3><p>'+rich(s.example)+' '+cite(s.source)+'</p>':'')+(s.figures||[]).map(figure).join('')+'</article>').join('')+sources()}
let index=0,flipped=false,review=false;
function cards(){state.cards=state.cards||{};const list=(d.cards||[]).filter(c=>!review||state.cards[c.id]==='review');if(index>=list.length)index=0;const c=list[index];el('app').innerHTML='<h2>Flashcards</h2><p class="muted">'+(review?'Review again':'All cards')+' · '+(c?index+1:0)+' / '+list.length+'</p>'+(c?'<div class="card"><p>'+rich(flipped?c.answer:c.question)+'</p>'+(flipped?cite(c.source):'')+'</div><button id="flip">'+(flipped?'Show question':'Show answer')+'</button><button id="known" class="secondary">Remembered</button><button id="again" class="secondary">Review again</button><button id="next" class="secondary">Next</button>':'<p>No cards in this set.</p>')+'<p><button id="filter" class="secondary">'+(review?'Show all':'Practice review cards')+'</button><button id="anki" class="secondary">Export Anki TSV</button></p>'+sources();if(c){el('flip').onclick=()=>{flipped=!flipped;cards()};for(const [id,val] of [['known','known'],['again','review']])el(id).onclick=()=>{state.cards[c.id]=val;save();flipped=false;if(!review)index++;cards()};el('next').onclick=()=>{index++;flipped=false;cards()}}el('filter').onclick=()=>{review=!review;index=0;flipped=false;cards()};el('anki').onclick=()=>download('flashcards.tsv',(d.cards||[]).map(c=>[c.question,c.answer+' ['+c.source+']'].map(x=>String(x).replace(/[\t\r\n]+/g,' ')).join('\t')).join('\n'),'text/tab-separated-values')}
function exam(){state.answers=state.answers||{};state.submitted=!!state.submitted;const qs=(d.questions||[]).filter(q=>!state.retry||state.retry.includes(q.id)),scored=qs.filter(q=>q.type==='choice'),correct=scored.filter(q=>Number(state.answers[q.id])===q.answer&&state.answers[q.id]!==undefined);el('app').innerHTML='<h2>Practice exam</h2><p class="muted">Time: '+esc(d.durationMinutes||'Untimed')+(d.durationMinutes?' minutes':'')+' <span id="clock"></span></p>'+(!state.started?'<button id="start">Start exam</button>':'')+qs.map((q,i)=>'<section class="question"><h3>'+(i+1)+'. '+rich(q.question)+'</h3>'+(q.type==='choice'?q.options.map((o,n)=>'<label><input type="radio" name="'+esc(q.id)+'" value="'+n+'" '+(String(state.answers[q.id])===String(n)?'checked':'')+' '+(state.submitted?'disabled':'')+'> '+rich(o)+'</label>').join(''):'<label>Your answer<textarea data-id="'+esc(q.id)+'" '+(state.submitted?'disabled':'')+'>'+esc(state.answers[q.id]||'')+'</textarea></label>')+(state.submitted?'<div class="result"><p>'+(q.type==='choice'?(state.answers[q.id]!==undefined&&Number(state.answers[q.id])===q.answer?'Correct':'Incorrect or unanswered')+': '+rich(q.options[q.answer]):'Reference answer: '+rich(q.answer))+'</p>'+(q.points?'<p>Scoring points: '+q.points.map(rich).join('; ')+'</p>':'')+'<p>'+rich(q.explanation)+' '+cite(q.source)+'</p><p>Review section: '+esc(secTitle(q.section))+'</p></div>':'')+'</section>').join('')+(state.submitted?'<p>Objective score: '+correct.length+' / '+scored.length+'. Short answers require self-assessment.</p><button id="retry">Redo incorrect objective questions</button><button id="reset" class="secondary">Restart all</button>':'<button id="submit">Submit exam</button>')+sources();if(el('start'))el('start').onclick=()=>{state.started=Date.now();save();exam()};document.querySelectorAll('input[type=radio]').forEach(x=>x.onchange=()=>{state.answers[x.name]=x.value;save()});document.querySelectorAll('textarea').forEach(x=>x.oninput=()=>{state.answers[x.dataset.id]=x.value;save()});if(el('submit'))el('submit').onclick=()=>{state.submitted=true;save();exam()};if(el('retry'))el('retry').onclick=()=>{const wrong=scored.filter(q=>state.answers[q.id]===undefined||Number(state.answers[q.id])!==q.answer).map(q=>q.id);if(!wrong.length){el('message').textContent='No incorrect objective questions to redo.';return}state.retry=wrong;state.answers={};state.submitted=false;state.started=Date.now();save();exam()};if(el('reset'))el('reset').onclick=()=>{state={};save();exam()};tick()}
function tick(){if(mode!=='exam'||!state.started||state.submitted||!d.durationMinutes)return;const clock=el('clock');if(!clock)return;const left=Math.max(0,Math.ceil((state.started+d.durationMinutes*60000-Date.now())/1000));clock.textContent='· '+Math.floor(left/60)+':'+String(left%60).padStart(2,'0')+' remaining';if(!left){state.submitted=true;save();exam()}}
function node(n){const kids=n.children||[],c=n.source?' '+cite(n.source):'';return kids.length?'<li><details open><summary>'+rich(n.title)+c+'</summary><ul>'+kids.map(node).join('')+'</ul></details></li>':'<li><span>'+rich(n.title)+c+'</span></li>'}
const mdNode=(n,depth)=>'  '.repeat(depth)+'- '+(n.title||'')+(n.source?' ['+n.source+']':'')+'\n'+(n.children||[]).map(c=>mdNode(c,depth+1)).join('');
const opmlNode=n=>'<outline text="'+esc(n.title||'')+'">'+(n.children||[]).map(opmlNode).join('')+'</outline>';
function mindmap(){const m=d.mindmap||{};el('app').innerHTML='<h2>Mind map</h2><ul class="tree">'+node(m)+'</ul><p><button id="md" class="secondary">Export Markdown</button><button id="opml" class="secondary">Export OPML</button></p>'+sources();el('md').onclick=()=>download('mindmap.md','# '+(m.title||d.title)+'\n'+mdNode(m,0),'text/markdown');el('opml').onclick=()=>download('mindmap.opml','<?xml version="1.0" encoding="UTF-8"?>\n<opml version="2.0"><head><title>'+esc(d.title)+'</title></head><body>'+opmlNode(m)+'</body></opml>','text/xml')}
function tools(){if(mode!=='flashcards'&&mode!=='exam')return;el('tools').innerHTML='<button id="export" class="secondary">Export progress</button><label class="file">Restore progress <input id="restore" type="file" accept="application/json"></label>';el('export').onclick=()=>download(d.packId+'-'+mode+'-progress.json',JSON.stringify({format:'study-progress-v1',packId:d.packId,mode,state},null,2),'application/json');el('restore').onchange=async e=>{try{const v=JSON.parse(await e.target.files[0].text());if(v.format!=='study-progress-v1'||v.packId!==d.packId||v.mode!==mode||!v.state||typeof v.state!=='object')throw Error();state=v.state;save();render();el('message').textContent='Progress restored.'}catch(err){el('message').textContent='Invalid or incompatible progress file.'}}}
function render(){if(mode==='notes')notes();else if(mode==='flashcards')cards();else if(mode==='exam')exam();else mindmap();renderMath()}
el('title').textContent=d.title;el('subtitle').textContent=d.subtitle||'Independent offline study artifact';tools();render();
setInterval(tick,1000);
</script></html>'''

args.output.mkdir(parents=True, exist_ok=True)
for mode in outputs:
    page = (template.replace("__LANG__", html.escape(data.get("language", "en"), quote=True))
                    .replace("__TITLE__", html.escape(data["title"]))
                    .replace("__MODE__", mode)
                    .replace("__DATA__", encoded)
                    .replace("__KATEX_CSS__", katex_css)
                    .replace("__KATEX_JS__", katex_js))
    (args.output / (mode + ".html")).write_text(page, encoding="utf-8")
