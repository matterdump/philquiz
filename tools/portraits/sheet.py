import os;os.chdir(os.path.dirname(os.path.abspath(__file__)));ROOT=os.path.abspath('../..')  # this folder, and the top of the repository
import sys
from playwright.sync_api import sync_playwright
N=sys.argv[1].split('|')
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':1500,'height':320*((len(N)+4)//5)});err=[];g.on('pageerror',lambda e:err.append(str(e)));g.on('console',lambda m:err.append(m.text));g.set_content('<body>');g.add_script_tag(content=open('faces.js',encoding='utf-8').read());print(err)
    g.evaluate("N=>{document.body.style.cssText='margin:0;font:600 14px sans-serif;text-align:center';document.body.innerHTML='<div style=\"display:grid;grid-template-columns:repeat(5,1fr)\">'+N.map(n=>`<div><div style='width:290px;height:290px;margin:auto'>${FACES.svg(n)}</div>${n}</div>`).join('')+'</div>'}",N);g.screenshot(path='sheet.png')
