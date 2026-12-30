import os;os.chdir(os.path.dirname(os.path.abspath(__file__)));ROOT=os.path.abspath('../..')  # this folder, and the top of the repository
import json,unicodedata,html
from playwright.sync_api import sync_playwright
d=json.load(open(ROOT+'/philosophers.json',encoding='utf-8'))
nm=lambda p:p.get('f') or p['n']
def key(p):
    n=unicodedata.normalize('NFKD',nm(p).replace('Ž','Z')).encode('ascii','ignore').decode().split();return (n[-1].lower(),n[0].lower())
M=[p for p in d if p.get('g')==1];L=sorted([p for p in d if p.get('l') and p.get('g')!=1],key=key)
print([nm(p) for p in M[:12]],[nm(p) for p in M[-6:]],len(M),len(L),'living majors',[nm(p) for p in M if p.get('l')])
with sync_playwright() as pw:
    g=pw.chromium.launch().new_page();err=[];g.on('pageerror',lambda e:err.append(str(e)));g.set_content('<body>');h=open(ROOT+'/index.html',encoding='utf-8').read();a=h.index('// Portraits of the major figures');g.add_script_tag(content=h[a:h.index('let QS=[',a)])
    cs=lambda P:''.join(f'<div class=c><div class=i>{s}</div><span{" class=s" if len(nm(p))>26 else ""}>{html.escape(nm(p))}</span></div>' for p,s in zip(P,g.evaluate("""N=>N.map(n=>FACES.svg(n)||'<div style="width:92px;height:92px;border-radius:50%;background:#d9a23c;font-size:46px;line-height:88px">📖</div>')""",[p['n'] for p in P])))
    body=f'<h1>Major figures <small>{len(M)}</small></h1><div class=w>{cs(M)}</div><h1 class=n>Living philosophers <small>{len(L)}, by surname</small></h1><div class=w>{cs(L)}</div>'
    print('missing',body.count('MISSING'),err)
    g.set_content('''<style>@page{size:Letter;margin:12mm 10mm 14mm}body{margin:0;font:600 9.5px/1.2 "Noto Sans","DejaVu Sans",sans-serif;text-align:center;color:#2a1a3a}h1{font-size:22px;margin:0 0 10px}h1.n{break-before:page}small{font-size:13px;font-weight:400;color:#6a5a78}.w{display:flex;flex-wrap:wrap}.c{width:16.66%;height:118px;break-inside:avoid;box-sizing:border-box;padding:0 3px}.s{font-size:8px}.i{width:92px;height:92px;margin:0 auto 4px}</style>'''+body)
    g.pdf(path='All portraits.pdf',prefer_css_page_size=True,print_background=True,display_header_footer=True,header_template='<i></i>',footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#888"><span class="pageNumber"></span></div>')
