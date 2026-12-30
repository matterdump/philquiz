import os;os.chdir(os.path.dirname(os.path.abspath(__file__)));ROOT=os.path.abspath('../..')  # this folder, and the top of the repository
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch();c=br.new_context(viewport={'width':390,'height':760});c.route('**/fonts.g*/**',lambda r:r.abort())
    g=c.new_page();err=[];g.on('pageerror',lambda e:err.append(str(e)));g.goto('http://127.0.0.1:8765/');g.wait_for_timeout(1200);g.click('#bpp')
    for i in range(40):
        g.locator('#ops button').first.click();g.click('#next')
    g.wait_for_timeout(1000);g.click('#seg button[data-v=living]');g.wait_for_timeout(1500);print(g.inner_text('#h1'),'|',g.inner_text('#why'))
    g.locator('#pic').screenshot(path='f1.png');g.wait_for_timeout(3500);g.locator('#pic').screenshot(path='f2.png')
    print(g.evaluate("()=>[getComputedStyle(document.querySelector('#pic .flip')).transform,document.querySelectorAll('#list .p').length]"),err)
