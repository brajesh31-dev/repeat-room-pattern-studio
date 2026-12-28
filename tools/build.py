from pathlib import Path
from html import escape
from urllib.parse import urlparse
import argparse,json,shutil
ROOT=Path(__file__).resolve().parents[1];D=json.loads((ROOT/'src/content.json').read_text());BASE=D['base'];P=urlparse(BASE).path;MOTIFS=D['motifs'];E=lambda v:escape(str(v),quote=True)
def url(r=''):return P+r
def img(name,alt):return f'<img src="{url("assets/"+name+".svg")}" width="1200" height="900" alt="{E(alt)}">'
def page(r,title,desc,body,section='',missing=False):
 links=''.join(f'<a href="{url(path)}"'+(' aria-current="page"' if section==key else '')+f'>{label}</a>' for key,path,label in [('home','','Studio'),('patterns','patterns/','Pattern index'),('bench','bench/','Repeat bench'),('about','about/','About')]);canon='<meta name="robots" content="noindex">' if missing else f'<link rel="canonical" href="{BASE+r}"><meta property="og:url" content="{BASE+r}">'
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(title)} — Repeat Room</title><meta name="description" content="{E(desc)}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta name="theme-color" content="#254bd7"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; connect-src 'none'; form-action 'none'; object-src 'none'; base-uri 'none'">{canon}<link rel="stylesheet" href="{url("assets/style.css")}"><link rel="icon" href="{url("assets/favicon.svg")}"><script type="module" src="{url("assets/app.mjs")}"></script></head><body><a class="skip" href="#main">Skip to content</a><header><a class="brand" href="{url()}">REPEAT ROOM<small>PATTERN STUDIES / FICTIONAL STUDIO</small></a><button class="menu" data-menu hidden aria-expanded="false" aria-controls="navigation">Menu</button><nav class="nav" data-nav id="navigation" aria-label="Primary">{links}</nav></header><main id="main" class="shell">{body}</main><footer><span>Fictional surface-pattern studies — no products, samples or manufacturing claims.</span><a href="{url("privacy/")}">Privacy &amp; provenance</a></footer></body></html>'''
def mast(label,title,text):return f'<section class="mast"><span class="label">{E(label)}</span><h1>{E(title)}</h1><p>{E(text)}</p></section>'
def cards():return '<div class="cards">'+''.join(f'<a class="card" href="{url("patterns/"+m["id"]+"/")}">{img(m["id"],"Original repeated geometric motif study of "+m["title"])}<span class="label">{E(m["number"])} / {E(m["descriptor"])}</span><h2>{E(m["title"])}</h2><p>{E(m["summary"])}</p></a>' for m in MOTIFS)+'</div>'
def art(a):
 a.mkdir(exist_ok=True)
 # Asymmetric original motifs. Each tile is square; the large plates assemble
 # independently selected quarter-turn patterns using inline vector geometry.
 tiles={
 'arc':'<rect width="400" height="400" fill="#f8edce"/><path d="M0 0H400V400A400 400 0 0 0 0 0Z" fill="#254bd7"/><path d="M0 0H200V200A200 200 0 0 0 0 0Z" fill="#ffb26b"/><circle cx="315" cy="315" r="46" fill="#213132"/>',
 'step':'<rect width="400" height="400" fill="#ffb26b"/><path d="M0 0H400V110H260V245H130V400H0Z" fill="#254bd7"/><path d="M290 0H400V245H290V400H180V245H290Z" fill="#f8edce"/><rect x="310" y="300" width="45" height="45" fill="#213132"/>',
 'seed':'<rect width="400" height="400" fill="#254bd7"/><ellipse cx="145" cy="140" rx="78" ry="135" transform="rotate(-45 145 140)" fill="#f8edce"/><ellipse cx="285" cy="280" rx="55" ry="92" transform="rotate(-45 285 280)" fill="#ffb26b"/><circle cx="327" cy="82" r="31" fill="#213132"/>'
 }
 def write(name,body,w=1200,h=900):
  (a/(name+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{body}</svg>\n')
 for motif,body in tiles.items():
  write(motif+'-tile',body,400,400)
  turns={'arc':[0,1,2,3,1,2,3,0,2,3,0,1],'step':[0,2,0,2,1,3,1,3,0,2,0,2],'seed':[0,0,1,1,2,2,3,3,1,1,0,0]}[motif]
  large='<rect width="1200" height="900" fill="#213132"/>'
  for i,turn in enumerate(turns):
   x=(i%4)*300;y=(i//4)*300
   large+=f'<g transform="translate({x} {y}) scale(.75) rotate({turn*90} 200 200)">{body}</g>'
  write(motif,large)
 cover='<rect width="1200" height="900" fill="#213132"/>'
 for i in range(12):
  motif=['arc','step','seed'][(i+i//4)%3];x=(i%4)*300;y=(i//4)*300
  cover+=f'<g transform="translate({x} {y}) scale(.75) rotate({(i%4)*90} 200 200)">{tiles[motif]}</g>'
 write('cover',cover)
 write('favicon','<rect width="64" height="64" fill="#254bd7"/><path d="M0 0H64V64A64 64 0 0 0 0 0Z" fill="#ffb26b"/><circle cx="49" cy="49" r="8" fill="#213132"/>',64,64)
def build(out):
 out.mkdir(exist_ok=True,parents=True);a=out/'assets';art(a)
 for name in ['app.mjs','model.mjs','style.css']:shutil.copyfile(ROOT/'src'/name,a/name)
 routes={}
 def put(r,title,desc,body,section='',missing=False):routes[r]=page(r,title,desc,body,section,missing)
 put('','A room for repeats','Fictional surface-pattern studio and actual local motif composer.',f'<section class="hero"><div class="hero-copy"><span class="label">Independent fictional pattern studio / Edition 01</span><h1>REPEAT<br>ROOM.</h1><p>Three original asymmetric motifs. Turn, mirror and synchronize their visual rhythm in a live local repeat bench. No products, samples or textile specifications.</p><a class="action" href="{url("bench/")}">Open repeat bench →</a></div>{img("cover","Original geometric repeat composed from asymmetric arcs, steps and ellipses")}</section><section class="strip"><h2>Motif index</h2><span class="label">01–03 / Original studies</span></section>{cards()}','home')
 put('patterns/','Pattern index','Three independently drawn fictional geometric motif studies.',mast('Edition 01 / Motifs','Pattern index.','Three independent shapes and three repeated plates. Explore how rotating an asymmetric tile changes the visual relationship between neighbouring marks.')+cards(),'patterns')
 for m in MOTIFS:
  put('patterns/'+m['id']+'/',m['title'],m['summary'],mast(m['number']+' / '+m['descriptor'],m['title']+'.',m['summary'])+f'<div class="detail">{img(m["id"],"Original repeated geometric pattern of "+m["title"])}<article class="prose"><h2>The visual study</h2><p>{E(m["note"])}</p><a class="action" href="{url("bench/?motif="+m["id"])}">Compose this motif →</a></article></div>','patterns')
 options=''.join(f'<option value="{m["id"]}">{E(m["title"])}</option>' for m in MOTIFS)
 buttons=''.join(f'<button type="button" class="tile" data-tile="{i}" data-turn="0" data-flip="false" tabindex="{0 if i==0 else -1}" aria-label="Tile {i//4+1}, {i%4+1}; 0 degrees. Rotate clockwise."><img src="{url("assets/arc-tile.svg")}" width="400" height="400" alt=""></button>' for i in range(16))
 put('bench/','Repeat bench','Local 4 by 4 motif composer with rotation, true reflection, synchronized repeat and undo.',mast('Live repeat / Current tab only','Turn the pattern.','Edit the sixteen motif orientations individually, synchronize a repeating 2×2 block, or mirror the whole board horizontally. This is a geometric composition exercise, not a textile production tool.')+f'<noscript><p>JavaScript is required for the local board. Original motif plates remain available in the pattern index.</p></noscript><section class="bench" data-bench hidden><div class="controls"><h2>Repeat controls</h2><div><label for="motif">Original motif</label><select id="motif">{options}</select></div><label for="repeat">Synchronize 2×2 <input type="checkbox" id="repeat"></label><button type="button" data-mirror>Mirror whole board</button><button type="button" data-undo disabled>Undo previous edit</button><button type="button" data-reset>Reset pattern</button><p class="tips">Click a tile or press Space/Enter to rotate it. Arrow keys move focus; synchronized repeat edits all four equivalent positions. Mirror changes column order and reflected orientation.</p></div><div class="board"><div class="board-head"><span>4×4 COMPOSITION</span><span>ORIGINAL MOTIF</span></div><div class="board-inner"><div class="tiles" role="group" aria-label="Pattern tiles">{buttons}</div></div><div class="board-foot"><p data-summary></p><p data-count></p><p class="status" data-status role="status" aria-live="polite"></p></div></div></section>','bench')
 put('about/','About','Fictional geometric surface-pattern studio.',mast('About / Fictional studio','A language of repeats.','Repeat Room is an imaginary surface-pattern studio built as an original browser template.')+'<article class="prose"><h2>Start with an asymmetric mark</h2><p>The three authored geometric motifs create different visual rhythm when rotated or mirrored. The larger illustrations assemble quarter turns of those marks into independent study plates.</p><h2>A local board</h2><p>Sixteen positions allow the reader to alter orientation, repeat a smaller block, mirror and undo. It is not a textile manufacturing design file, product, physical sample or printing specification.</p></article>','about')
 put('privacy/','Privacy','Current-tab-only geometric composition and original art.',mast('Privacy / Local only','Nothing is sent.','No account, storage, personal information, uploads, downloads, orders, bookings, external submissions or analytics.')+'<article class="prose"><h2>Pattern state</h2><p>Motif, rotations, mirror and undo history exist in this tab only. A valid existing motif parameter can initialise the board. Nothing is transmitted.</p><h2>Original artwork</h2><p>Eight vector assets include three motif tiles, three composed studies, cover and favicon. No copied textile pattern, external asset or actual commercial product is included.</p></article>')
 put('404.html','Missing motif','The requested fictional pattern route is missing.',mast('404 / Missing motif','Between repeats.','This route is not part of the edition.')+f'<p><a class="action" href="{url()}">Return to studio</a></p>',missing=True)
 for r,html in routes.items():
  f=out/(r if r.endswith('.html') else r+'index.html');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(html+'\n')
 (out/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+BASE+r+'</loc></url>' for r in routes if r!='404.html')+'</urlset>\n');(out/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+BASE+'sitemap.xml\n');(out/'.nojekyll').write_text('')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'site');build(p.parse_args().output)
