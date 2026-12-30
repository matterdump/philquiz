import os;os.chdir(os.path.dirname(os.path.abspath(__file__)));ROOT=os.path.abspath('../..')  # this folder, and the top of the repository
from playwright.sync_api import sync_playwright
import re
h=open(ROOT+'/index.html',encoding='utf-8').read(); a=h.index('// Portraits of the major figures'); b=h.index('let QS=[',a)
old=h[a:b]; new=open('faces.js',encoding='utf-8').read()
names=re.findall(r'"n":"([^"]+)"',open(ROOT+'/philosophers.json',encoding='utf-8').read())
with sync_playwright() as p:
    br=p.chromium.launch();R=[]
    for js in (old,new):
        g=br.new_page();g.set_content('<body>');g.add_script_tag(content=js);R.append(g.evaluate("n=>n.map(x=>{try{return FACES.svg(x)||''}catch{return ''}})",names))
print('changed:',[n for n,x,y in zip(names,*R) if x!=y])
open(ROOT+'/index.html','w',encoding='utf-8',newline='\n').write(h[:a]+new+h[b:])
