"""Build a self-contained offline practice quiz from a reviewed study-data JSON file.

The generated HTML embeds its content, KaTeX and the math fonts, so it needs no
server, external scripts or network access and can be shared as a single file.
Interface labels are English; translate the visible strings in a workspace copy of
this script when the requested output language differs from English.
"""
import argparse
import base64
import html
import json
import re
from pathlib import Path

VENDOR = Path(__file__).resolve().parent.parent / "vendor" / "katex"
FONT_SRC = re.compile(r'src:url\(fonts/([^)]+?)\.woff2\)[^;]*;')


def katex_assets():
    """Inline katex.min.css and katex.min.js, embedding woff2 fonts as data URIs."""
    def embed(match):
        data = base64.b64encode((VENDOR / "fonts" / (match.group(1) + ".woff2")).read_bytes()).decode("ascii")
        return 'src:url(data:font/woff2;base64,' + data + ') format("woff2");'
    css = FONT_SRC.sub(embed, (VENDOR / "katex.min.css").read_text(encoding="utf-8"))
    return css, (VENDOR / "katex.min.js").read_text(encoding="utf-8")


def validate(data):
    for key in ("packId", "title", "sources", "sections", "questions"):
        if not data.get(key):
            raise ValueError("Missing " + key)
    sources = {s["id"] for s in data["sources"]}
    sections = {s["id"] for s in data["sections"]}
    ids = [question["id"] for question in data["questions"]]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate question ID")
    for question in data["questions"]:
        if question["source"] not in sources:
            raise ValueError("Invalid source reference: " + question["id"])
        if question.get("section") not in sections:
            raise ValueError("Invalid section reference: " + question["id"])
        if question["type"] not in ("choice", "short"):
            raise ValueError("Unsupported question type: " + question["id"])
        if question["type"] == "choice" and (not isinstance(question["answer"], int) or not 0 <= question["answer"] < len(question["options"])):
            raise ValueError("Invalid choice answer: " + question["id"])


parser = argparse.ArgumentParser()
parser.add_argument("data", type=Path)
parser.add_argument("--output", required=True, type=Path)
args = parser.parse_args()

data = json.loads(args.data.read_text(encoding="utf-8-sig"))
validate(data)
katex_css, katex_js = katex_assets()
encoded = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")

template = r'''<!doctype html>
<html lang="__LANG__"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>__TITLE__ - Quiz</title>
<style>__KATEX_CSS__</style>
<style>
:root{--accent:#1b625a;--accent2:#bf7835;--line:#d7e0d8;--soft:#eef3ee;--paper:#f4f1e8}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:#1a3434;font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
header,main,footer{max-width:900px;margin:auto;padding:1.4rem}
header{border-bottom:3px solid var(--accent);margin-bottom:1.4rem}
header .kicker{letter-spacing:.16em;text-transform:uppercase;font-size:.7rem;color:var(--accent2);margin:0 0 .35rem}
h1{font-size:clamp(1.8rem,4.5vw,2.9rem);line-height:1.12;margin:.1rem 0 .4rem}
h2{margin:2rem 0 .6rem;line-height:1.2}
h3{margin:1.1rem 0 .4rem}
a{color:#0a635a}
article,.question{background:#fff;border:1px solid var(--line);border-radius:.8rem;padding:1.3rem 1.4rem;margin:1rem 0}
article{padding:1rem 1.2rem;margin:.6rem 0}
button,.file{font:inherit;background:var(--accent);color:#fff;border:0;border-radius:.45rem;padding:.55rem 1rem;margin:.3rem .35rem .3rem 0;cursor:pointer}
button.secondary,.file{background:var(--soft);color:#173b37}
button:focus-visible,a:focus-visible,input:focus-visible,summary:focus-visible{outline:3px solid #d88938}
small,.muted{color:#53706a}
label{display:block;margin:.55rem 0}
textarea{width:100%;min-height:5rem;font:inherit}
.result{border-left:4px solid var(--accent2);padding:.1rem 0 .1rem 1rem;margin-top:.7rem}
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
const d=JSON.parse(document.getElementById('data').textContent),key='kiword:quiz:'+(d.packId||'');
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
function quiz(){state.answers=state.answers||{};state.submitted=!!state.submitted;const qs=(d.questions||[]).filter(q=>!state.retry||state.retry.includes(q.id)),scored=qs.filter(q=>q.type==='choice'),correct=scored.filter(q=>Number(state.answers[q.id])===q.answer&&state.answers[q.id]!==undefined);el('app').innerHTML='<h2>Practice quiz</h2><p class="muted">Time: '+esc(d.durationMinutes||'Untimed')+(d.durationMinutes?' minutes':'')+' <span id="clock"></span></p>'+(!state.started?'<button id="start">Start quiz</button>':'')+qs.map((q,i)=>'<section class="question"><h3>'+(i+1)+'. '+rich(q.question)+'</h3>'+(q.type==='choice'?q.options.map((o,n)=>'<label><input type="radio" name="'+esc(q.id)+'" value="'+n+'" '+(String(state.answers[q.id])===String(n)?'checked':'')+' '+(state.submitted?'disabled':'')+'> '+rich(o)+'</label>').join(''):'<label>Your answer<textarea data-id="'+esc(q.id)+'" '+(state.submitted?'disabled':'')+'>'+esc(state.answers[q.id]||'')+'</textarea></label>')+(state.submitted?'<div class="result"><p>'+(q.type==='choice'?(state.answers[q.id]!==undefined&&Number(state.answers[q.id])===q.answer?'Correct':'Incorrect or unanswered')+': '+rich(q.options[q.answer]):'Reference answer: '+rich(q.answer))+'</p>'+(q.points?'<p>Scoring points: '+q.points.map(rich).join('; ')+'</p>':'')+'<p>'+rich(q.explanation)+' '+cite(q.source)+'</p><p>Review section: '+esc(secTitle(q.section))+'</p></div>':'')+'</section>').join('')+(state.submitted?'<p>Objective score: '+correct.length+' / '+scored.length+'. Short answers require self-assessment.</p><button id="retry">Redo incorrect objective questions</button><button id="reset" class="secondary">Restart all</button>':'<button id="submit">Submit quiz</button>')+sources();if(el('start'))el('start').onclick=()=>{state.started=Date.now();save();quiz()};document.querySelectorAll('input[type=radio]').forEach(x=>x.onchange=()=>{state.answers[x.name]=x.value;save()});document.querySelectorAll('textarea').forEach(x=>x.oninput=()=>{state.answers[x.dataset.id]=x.value;save()});if(el('submit'))el('submit').onclick=()=>{state.submitted=true;save();quiz()};if(el('retry'))el('retry').onclick=()=>{const wrong=scored.filter(q=>state.answers[q.id]===undefined||Number(state.answers[q.id])!==q.answer).map(q=>q.id);if(!wrong.length){el('message').textContent='No incorrect objective questions to redo.';return}state.retry=wrong;state.answers={};state.submitted=false;state.started=Date.now();save();quiz()};if(el('reset'))el('reset').onclick=()=>{state={};save();quiz()};tick();renderMath()}
function tick(){if(!state.started||state.submitted||!d.durationMinutes)return;const clock=el('clock');if(!clock)return;const left=Math.max(0,Math.ceil((state.started+d.durationMinutes*60000-Date.now())/1000));clock.textContent='· '+Math.floor(left/60)+':'+String(left%60).padStart(2,'0')+' remaining';if(!left){state.submitted=true;save();quiz()}}
function tools(){el('tools').innerHTML='<button id="export" class="secondary">Export progress</button><label class="file">Restore progress <input id="restore" type="file" accept="application/json"></label>';el('export').onclick=()=>download(d.packId+'-quiz-progress.json',JSON.stringify({format:'study-progress-v1',packId:d.packId,mode:'quiz',state},null,2),'application/json');el('restore').onchange=async e=>{try{const v=JSON.parse(await e.target.files[0].text());if(v.format!=='study-progress-v1'||v.packId!==d.packId||v.mode!=='quiz'||!v.state||typeof v.state!=='object')throw Error();state=v.state;save();quiz();el('message').textContent='Progress restored.'}catch(err){el('message').textContent='Invalid or incompatible progress file.'}}}
el('title').textContent=d.title;el('subtitle').textContent=d.subtitle||'Independent offline study artifact';tools();quiz();
setInterval(tick,1000);
</script></html>'''

args.output.mkdir(parents=True, exist_ok=True)
page = (template.replace("__LANG__", html.escape(data.get("language", "en"), quote=True))
                .replace("__TITLE__", html.escape(data["title"]))
                .replace("__DATA__", encoded)
                .replace("__KATEX_CSS__", katex_css)
                .replace("__KATEX_JS__", katex_js))
(args.output / "quiz.html").write_text(page, encoding="utf-8")
