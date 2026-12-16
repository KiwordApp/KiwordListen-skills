"""Build a self-contained offline mind map from a reviewed study-data JSON file.

The generated HTML embeds its content, so it needs no server, external scripts or
network access and can be shared as a single file. Mind map node titles are plain
text. Interface labels are English; translate the visible strings in a workspace
copy of this script when the requested output language differs from English.
"""
import argparse
import html
import json
from pathlib import Path


def validate(data):
    for key in ("packId", "title", "sources", "mindmap"):
        if not data.get(key):
            raise ValueError("Missing " + key)
    sources = {s["id"] for s in data["sources"]}

    def walk(node):
        if node.get("source") and node["source"] not in sources:
            raise ValueError("Invalid source reference: " + str(node.get("title")))
        for child in node.get("children", []):
            walk(child)

    walk(data["mindmap"])


parser = argparse.ArgumentParser()
parser.add_argument("data", type=Path)
parser.add_argument("--output", required=True, type=Path)
args = parser.parse_args()

data = json.loads(args.data.read_text(encoding="utf-8-sig"))
validate(data)
encoded = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")

template = r'''<!doctype html>
<html lang="__LANG__"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>__TITLE__ - Mind map</title>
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
article{background:#fff;border:1px solid var(--line);border-radius:.8rem;padding:1rem 1.2rem;margin:.6rem 0}
button,.file{font:inherit;background:var(--accent);color:#fff;border:0;border-radius:.45rem;padding:.55rem 1rem;margin:.3rem .35rem .3rem 0;cursor:pointer}
button.secondary,.file{background:var(--soft);color:#173b37}
button:focus-visible,a:focus-visible,summary:focus-visible{outline:3px solid #d88938}
small,.muted{color:#53706a}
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
<script>
const d=JSON.parse(document.getElementById('data').textContent);
const el=id=>document.getElementById(id);
const esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const cite=id=>'<a href="#source-'+esc(id)+'">['+esc(id)+']</a>';
function download(name,content,type){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([content],{type}));a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)}
function sources(){return '<details id="source-index"><summary>Source index</summary>'+ (d.sources||[]).map(s=>'<article id="source-'+esc(s.id)+'"><strong>'+esc(s.id)+' · '+esc(s.title)+'</strong><p class="muted">'+esc(s.location||'')+(s.verified===false?' (location unverified)':'')+'</p>'+(s.excerpt?'<p>'+esc(s.excerpt)+'</p>':'')+'<p class="muted">'+esc(s.path||s.url||'Source supplied in chat')+'</p></article>').join('')+'</details>'}
function node(n){const kids=n.children||[],c=n.source?' '+cite(n.source):'';return kids.length?'<li><details open><summary>'+esc(n.title)+c+'</summary><ul>'+kids.map(node).join('')+'</ul></details></li>':'<li><span>'+esc(n.title)+c+'</span></li>'}
const mdNode=(n,depth)=>'  '.repeat(depth)+'- '+(n.title||'')+(n.source?' ['+n.source+']':'')+'\n'+(n.children||[]).map(c=>mdNode(c,depth+1)).join('');
const opmlNode=n=>'<outline text="'+esc(n.title||'')+'">'+(n.children||[]).map(opmlNode).join('')+'</outline>';
const m=d.mindmap||{};
el('app').innerHTML='<h2>Mind map</h2><ul class="tree">'+node(m)+'</ul><p><button id="md" class="secondary">Export Markdown</button><button id="opml" class="secondary">Export OPML</button></p>'+sources();
el('md').onclick=()=>download('mindmap.md','# '+(m.title||d.title)+'\n'+mdNode(m,0),'text/markdown');
el('opml').onclick=()=>download('mindmap.opml','<?xml version="1.0" encoding="UTF-8"?>\n<opml version="2.0"><head><title>'+esc(d.title)+'</title></head><body>'+opmlNode(m)+'</body></opml>','text/xml');
el('title').textContent=d.title;el('subtitle').textContent=d.subtitle||'Independent offline study artifact';
</script></html>'''

args.output.mkdir(parents=True, exist_ok=True)
page = (template.replace("__LANG__", html.escape(data.get("language", "en"), quote=True))
                .replace("__TITLE__", html.escape(data["title"]))
                .replace("__DATA__", encoded))
(args.output / "mindmap.html").write_text(page, encoding="utf-8")
