"""Typeset the original Markdown sections without rewriting their text."""
from pathlib import Path as P
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import os,subprocess
styles=P('tools/print.css').read_text()+"""
.guide h1{font-size:22pt}
.guide col{width:auto!important}
.guide table{font-size:9.5pt;line-height:1.3}
.guide :is(th,td){padding:5px 6px}
.guide td:first-child{font-weight:700}
.guide .defense th:nth-child(3){min-width:98px}
.guide .audit td:first-child{width:24%}
.guide ul{padding-left:18px}
.guide li{margin-bottom:8px}
.guide .student p strong:first-child{display:block;margin:13px 0 3px}
.guide .student p{margin-bottom:9px}
.guide .student li{margin:0 0 19px}
.guide pre{font-size:9.4pt;line-height:1.42}
.guide .check ul,.guide .student ul{list-style:none;padding:0}
.guide .check li{padding:11px 0;margin:0;display:flex;border-bottom:1px solid #ccc;gap:10px}
.guide input{accent-color:black;flex-shrink:0;appearance:none;border:1px solid #444;width:13px;height:13px}
.guide input:checked{background:#111;box-shadow:inset 0 0 0 2px white}
.guide .readme{font-size:11.2pt;line-height:1.48}
.guide .readme pre{font-size:9.8pt;line-height:1.48;padding:14px}
.guide .readme h2{margin-top:25px}
.guide .readme p{margin-bottom:16px}
.guide .dense.audit table{font-size:9.1pt}
.guide .dense.audit h2{margin-top:14px}
.guide .dense{font-size:10pt;line-height:1.35}
.guide .dense table{font-size:9.25pt}
.guide .dense :is(td,th){padding:4px 5px}
.guide .dense li{margin-bottom:5px}
.guide .introguide p:nth-of-type(1){font-size:12pt;line-height:1.42}
.guide .introguide td:first-child{width:40%}
.guide .contributions td:nth-child(2){width:24%}
.guide .contributions td:first-child{width:25%}
"""
plan={'README':[(0,10,'introguide'),(10,16,''),(16,21,''),(21,30,''),(30,None,'')], 'DEFENSE':[(0,7,'dense'),(7,15,'student'),(15,24,'student'),(24,32,'student'),(32,None,'student')],'AUDIT':[(0,8,'dense'),(8,13,'dense'),(13,None,'check')],'CHANGELOG':[(0,None,'dense')],'CONTRIBUTIONS':[(0,None,'')]}
def parts(name):
 raw=subprocess.check_output(['pandoc',name+'.md','--no-highlight','--wrap=none','-t','html'],text=True)
 nodes=BeautifulSoup(raw,'html.parser').find_all(recursive=False)
 for a,b,kind in plan[name]:
  group=nodes[a:b]
  assert group[0].name in ('h1','h2','h3'), (name,a)
  group[0].name='h1'
  content=''.join(map(str,group)).replace('href="docs/','href="')
  if name=='README' and a==16:
   content+='<img src="midterm/Final_CRD.svg" style="width:95%;margin-top:24px">'
  yield name,kind,content
def save(filename,src):
 html='<!doctype html><meta charset="utf-8"><title>Job Portal · '+filename+'</title><style>'+styles+'</style><body class="guide">'
 for n,(name,kind,t) in enumerate((item for k in src for item in parts(k)),1):
  html+=f'<section class="{name.lower()} {kind}"><header><span>Job Portal　 /　 {name}</span><span>Topic 11</span></header><article>{t}</article><footer><span>RBDNoSQL 2217　 /　 Project documentation</span><span>{n:02}</span></footer></section>'
 f=P('docs/'+filename+'.html')
 f.write_text(html+'</body>')
 page.goto(f.resolve().as_uri());page.evaluate('document.fonts.ready')
 print(filename,page.evaluate('Array.from(document.querySelectorAll("article")).map(x=>Math.round(x.nextElementSibling.getBoundingClientRect().top-x.getBoundingClientRect().bottom))'))
 page.evaluate("""Array.from(document.links).forEach(a=>{if(a.protocol==="file:"){a.removeAttribute("href");a.style.textDecoration="none"}})""")
 page.pdf(path=str(f.with_suffix('.pdf')),prefer_css_page_size=True,print_background=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--disable-gpu'])
 page=b.new_page();page.emulate_media(media='print')
 save('README',['README'])
 save('Defense_and_Audit',['DEFENSE','AUDIT','CHANGELOG','CONTRIBUTIONS'])
 b.close()
