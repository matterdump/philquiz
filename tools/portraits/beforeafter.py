# python3 -I beforeafter.py "Sheet name" "Name|Name|..."  -> first drawing beside the current one. Uses the "n" keys from philosophers.json.
import os;os.chdir(os.path.dirname(os.path.abspath(__file__)));ROOT=os.path.abspath('../..')  # this folder, and the top of the repository
from playwright.sync_api import sync_playwright
import json,re
import subprocess
def js(c):
    if c=='NEW':return open('faces.js',encoding='utf-8').read()
    h=subprocess.run(['git','-C',ROOT,'show',c+':index.html'],capture_output=True,text=True).stdout;a=h.index('// Portraits of the major figures');return h[a:h.index('let QS=[',a)]
full={}
for l in open(ROOT+'/philosophers.json',encoding='utf-8'):
    l=l.strip().rstrip(',')
    if l[:1]=='{':
        d=json.loads(l);full[d['n']]=d.get('f') or d['n']
import sys
TITLE=sys.argv[1];ch=sys.argv[2].split("|")
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.set_content('<body>');first={}
    C=['cdbc502','0876a96','1bd7329','7cf4eec','effae2a','409ee62','e71237e','bd115e8']
    names=list(full);born={}
    for c in C+['NEW']:
        g=b.new_page();g.set_content('<body>');g.add_script_tag(content=js(c))
        for n in names:
            al=['Žižek'] if n=='Slavoj Žižek' else []
            s=None
            for k in [n]+al:
                s=s or g.evaluate("k=>{try{return FACES.svg(k)||''}catch{return ''}}",k)
            if s and n not in first:first[n]=s;born[n]=c
    final={n:g.evaluate("k=>FACES.svg(k)",n) for n in ch}
    print([n for n in names if born.get(n) in('7cf4eec','effae2a','409ee62','1bd7329')])
    ch.sort(key=lambda n:full[n].split()[-1]);print(len(ch),ch,[n for n in ch if first[n]==final[n]])
    k=60
    for i in range(0,len(ch),k):
        g=b.new_page(viewport={'width':1080,'height':600})
        cell=lambda n:f'<div style="background:#fff;border-radius:18px;padding:16px 10px"><div style="font-size:25px;margin-bottom:10px">{full[n]}</div><div style="display:flex;justify-content:center;gap:14px">'+''.join(f'<div><div style="width:230px;height:230px">{s}</div><div style="font-size:19px;font-weight:400;margin-top:6px">{t}</div></div>' for s,t in((first[n],'First'),(final[n],'Now')))+'</div></div>'
        g.set_content('<body style="margin:0;padding:14px;background:#e9e4f0;font:700 20px sans-serif;text-align:center"><div style="display:grid;grid-template-columns:1fr 1fr;gap:12px">'+''.join(map(cell,ch[i:i+k]))+'</div>')
        g.screenshot(path=TITLE+'.png',full_page=True)
