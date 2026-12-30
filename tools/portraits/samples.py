# remake the start page's sample cards, with the same people as before, using the quiz's own card maker
import os;os.chdir(os.path.dirname(os.path.abspath(__file__)));ROOT=os.path.abspath('../..')  # this folder, and the top of the repository
import sys,json,base64,io
from playwright.sync_api import sync_playwright
from PIL import Image
FD='fonts/'
css=''.join(f"@font-face{{font-family:'Alegreya Sans';font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(f'{FD}alegreya-sans-{s}-{w}-normal.woff2','rb').read()).decode()}) format('woff2');unicode-range:{r}}}" for w in(400,700,800) for s,r in(('latin','U+0000-00FF,U+2000-206F'),('latin-ext','U+0100-02FF,U+1E00-1E9F,U+1EF2-1EFF'),('vietnamese','U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+1EA0-1EF9')))
S=[('aristotle','Marble',0,['Aristotle','Galen','Chrysippus','Zeno of Citium','Seneca'],['Stoicism','Early Aristotelianism','Aristotelianism','Cynics, Cyrenaics and Megarians','German idealism'],None),
('beauvoir','Ocean',0,['de Beauvoir','Sartre','Foucault','Fanon','Camus'],['Post-structuralism','Existentialism','Structuralism','Socialism','Positivism and sociology'],None),
('confucius','Night',0,['Confucius','Itō Jinsai','Mencius','Wang Fuzhi','Feng Youlan'],['Confucianism','Early Confucianism','Neo-Confucianism','Tokugawa Japanese thought','Modern Chinese and Japanese thought'],None),
('hume','Bubblegum',1,['Hume','Hobbes','Mackie','Neurath','C. L. Stevenson'],['Logical positivism','Philosophical naturalism','Analytic ethics and political philosophy','British empiricism','Pragmatism'],[21,'Moral judgment','non-cognitivism']),
('laozi','Marble',0,['Laozi','Wang Bi','Zhuangzi','Thoreau','Upanishads'],['Daoism','Zen','Sufism','Mahāyāna','Christian mysticism'],None),
('lewis','Night',1,['David Lewis','Mackie','Russell','Gramsci','Lukács'],['French materialism','Critical theory','Later analytic philosophy','Western and post-Marxism','Marxism'],[26,'Mental content','internalism']),
('nietzsche','Bubblegum',0,['Nietzsche','Heidegger','Langer','Deleuze','Feyerabend'],['Philosophical naturalism','Contemporary analytic philosophy','Existentialism','Anarchism','Critical rationalism'],None),
('russell','Ocean',1,['Russell','C. L. Stevenson','R. M. Hare','Han Fei','Hempel'],['Logical positivism','Analytic ethics and political philosophy','Early analytic philosophy','Marxism','Positivism and sociology'],[13,'Trolley problem','don’t switch']),
('singer','Sunshine',1,['Peter Singer','Kang Youwei','Śāntideva','Dōgen','Godwin'],['Mahāyāna','Zen','Yogācāra and Buddhist logic','Madhyamaka','Analytic ethics and political philosophy'],[5,'External world','skepticism']),
('wollstonecraft','Sunshine',0,['Wollstonecraft','ʿAbduh','Gyekye','Condillac','Reid'],['Modern Islamic thought','British moralists and Scottish Enlightenment','Classical liberalism','African philosophy','The Enlightenment'],None)]
h=open(ROOT+'/index.html',encoding='utf-8').read()
a="// the survey quiz's card comes in two versions";assert h.count(a)==1
h=h.replace(a,"window.__mk=async(sk,sv,N,T,H)=>{const by=n=>{const p=PH0.find(p=>p.n===n);if(!p)throw Error('no '+n);return{p}},t=n=>{const i=TR.indexOf(n);if(i<0)throw Error('no '+n);return{t:i}};__shot={sv:!!sv,l:N.map(by),T:T.map(t)};__hot=H&&{pct:H[0],topic:H[1],said:H[2]};skin=sk;return(await card(SKINS[sk])).toDataURL()};let __shot=null,__hot=null;\n"+a)
h=h.replace("function pickShot(){","function pickShot(){if(__shot)return __shot;").replace("function hottest(){","function hottest(){if(__hot)return __hot;")
h=h.replace('</head>','<style>'+css+'</style></head>') if '</head>' in h else h.replace('<body','<style>'+css+'</style><body',1)
out=ROOT+'/samples/' if len(sys.argv)>1 else 'smp/'
import os;os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    g=p.chromium.launch().new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)))
    g.route('**/fonts.g*/**',lambda r:r.abort());g.route('http://127.0.0.1:8765/',lambda r:r.fulfill(body=h,content_type='text/html'))
    g.goto('http://127.0.0.1:8765/');g.wait_for_timeout(1500)
    for x in S:
        u=g.evaluate('a=>__mk(...a)',list(x[1:]));Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB').resize((540,960),Image.LANCZOS).save(out+x[0]+'.webp',quality=88,method=6)
    print(e)
M=Image.new('RGB',(5*400,2*711),'white')
for i,x in enumerate(S):M.paste(Image.open(out+x[0]+'.webp').resize((395,702)),((i%5)*400,(i//5)*711))
M.save('smp.png')
