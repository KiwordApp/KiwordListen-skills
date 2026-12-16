"""Build a self-contained offline flashcard deck from a reviewed study-data JSON file.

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
    for key in ("packId", "title", "sources", "sections", "cards"):
        if not data.get(key):
            raise ValueError("Missing " + key)
    sources = {s["id"] for s in data["sources"]}
    sections = {s["id"] for s in data["sections"]}
    ids = [card["id"] for card in data["cards"]]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate card ID")
    for card in data["cards"]:
        if card["source"] not in sources:
            raise ValueError("Invalid source reference: " + card["id"])
        if card.get("section") not in sections:
            raise ValueError("Invalid section reference: " + card["id"])


parser = argparse.ArgumentParser()
parser.add_argument("data", type=Path)
parser.add_argument("--output", required=True, type=Path)
args = parser.parse_args()

data = json.loads(args.data.read_text(encoding="utf-8-sig"))
validate(data)
katex_css, katex_js = katex_assets()
encoded = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")

template = r'''<!doctype html>
<html lang="__LANG__"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>__TITLE__ - Flashcards</title>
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
a{color:#0a635a}
article,.card{background:#fff;border:1px solid var(--line);border-radius:.8rem;padding:1.3rem 1.4rem;margin:1rem 0}
article{padding:1rem 1.2rem;margin:.6rem 0}
button,.file{font:inherit;background:var(--accent);color:#fff;border:0;border-radius:.45rem;padding:.55rem 1rem;margin:.3rem .35rem .3rem 0;cursor:pointer}
button.secondary,.file{background:var(--soft);color:#173b37}
button:focus-visible,a:focus-visible,input:focus-visible,summary:focus-visible{outline:3px solid #d88938}
small,.muted{color:#53706a}
label{display:block;margin:.55rem 0}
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
const d=JSON.parse(document.getElementById('data').textContent),key='kiword:flashcards:'+(d.packId||'');
const el=id=>document.getElementById(id);
const esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function rich(t){if(t==null)return'';const s=String(t),re=/\$\$([^$]+)\$\$|\$([^$]+)\$/g;let out='',last=0,m;while((m=re.exec(s))){out+=esc(s.slice(last,m.index));out+='<span class="math" data-tex="'+esc(m[1]!==undefined?m[1]:m[2])+'" data-display="'+(m[1]!==undefined?'1':'0')+'"></span>';last=re.lastIndex}return out+esc(s.slice(last))}
const cite=id=>'<a href="#source-'+esc(id)+'">['+esc(id)+']</a>';
let state={};try{state=JSON.parse(localStorage.getItem(key)||'{}')}catch(e){}
function save(){try{localStorage.setItem(key,JSON.stringify(state))}catch(e){el('message').textContent='Browser storage unavailable; export progress.'}}
function download(name,content,type){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([content],{type}));a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)}
function renderMath(){if(typeof katex==='undefined')return;document.querySelectorAll('[data-tex]').forEach(e=>{try{katex.render(e.getAttribute('data-tex'),e,{throwOnError:false,displayMode:e.getAttribute('data-display')==='1'})}catch(err){e.textContent=e.getAttribute('data-tex')}})}
function sources(){return '<details id="source-index"><summary>Source index</summary>'+ (d.sources||[]).map(s=>'<article id="source-'+esc(s.id)+'"><strong>'+esc(s.id)+' · '+esc(s.title)+'</strong><p class="muted">'+esc(s.location||'')+(s.verified===false?' (location unverified)':'')+'</p>'+(s.excerpt?'<p>'+esc(s.excerpt)+'</p>':'')+'<p class="muted">'+esc(s.path||s.url||'Source supplied in chat')+'</p></article>').join('')+'</details>'}
let index=0,flipped=false,review=false;
function cards(){state.cards=state.cards||{};const list=(d.cards||[]).filter(c=>!review||state.cards[c.id]==='review');if(index>=list.length)index=0;const c=list[index];el('app').innerHTML='<h2>Flashcards</h2><p class="muted">'+(review?'Review again':'All cards')+' · '+(c?index+1:0)+' / '+list.length+'</p>'+(c?'<div class="card"><p>'+rich(flipped?c.answer:c.question)+'</p>'+(flipped?cite(c.source):'')+'</div><button id="flip">'+(flipped?'Show question':'Show answer')+'</button><button id="known" class="secondary">Remembered</button><button id="again" class="secondary">Review again</button><button id="next" class="secondary">Next</button>':'<p>No cards in this set.</p>')+'<p><button id="filter" class="secondary">'+(review?'Show all':'Practice review cards')+'</button><button id="anki" class="secondary">Export Anki TSV</button></p>'+sources();if(c){el('flip').onclick=()=>{flipped=!flipped;cards()};for(const [id,val] of [['known','known'],['again','review']])el(id).onclick=()=>{state.cards[c.id]=val;save();flipped=false;if(!review)index++;cards()};el('next').onclick=()=>{index++;flipped=false;cards()}}el('filter').onclick=()=>{review=!review;index=0;flipped=false;cards()};el('anki').onclick=()=>download('flashcards.tsv',(d.cards||[]).map(c=>[c.question,c.answer+' ['+c.source+']'].map(x=>String(x).replace(/[\t\r\n]+/g,' ')).join('\t')).join('\n'),'text/tab-separated-values');renderMath()}
function tools(){el('tools').innerHTML='<button id="export" class="secondary">Export progress</button><label class="file">Restore progress <input id="restore" type="file" accept="application/json"></label>';el('export').onclick=()=>download(d.packId+'-flashcards-progress.json',JSON.stringify({format:'study-progress-v1',packId:d.packId,mode:'flashcards',state},null,2),'application/json');el('restore').onchange=async e=>{try{const v=JSON.parse(await e.target.files[0].text());if(v.format!=='study-progress-v1'||v.packId!==d.packId||v.mode!=='flashcards'||!v.state||typeof v.state!=='object')throw Error();state=v.state;save();cards();el('message').textContent='Progress restored.'}catch(err){el('message').textContent='Invalid or incompatible progress file.'}}}
function render(){cards()}
el('title').textContent=d.title;el('subtitle').textContent=d.subtitle||'Independent offline study artifact';tools();render();
</script></html>'''

args.output.mkdir(parents=True, exist_ok=True)
page = (template.replace("__LANG__", html.escape(data.get("language", "en"), quote=True))
                .replace("__TITLE__", html.escape(data["title"]))
                .replace("__DATA__", encoded)
                .replace("__KATEX_CSS__", katex_css)
                .replace("__KATEX_JS__", katex_js))
(args.output / "flashcards.html").write_text(page, encoding="utf-8")
