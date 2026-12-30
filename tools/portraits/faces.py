from playwright.sync_api import sync_playwright
def P(d,f,s='none',w=0): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def C(x,y,r,f,s='none',w=0): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
def E(x,y,rx,ry,f,o=1): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" opacity="{o}"/>'
def shade(h,k):
    r=[int(h[i:i+2],16) for i in (1,3,5)]
    return '#'+''.join(f'{max(0,min(255,round(v*k if k<1 else v+(255-v)*(k-1)))):02x}' for v in r)
SK={'l':'#f2c29c','m':'#e8ad84','t':'#cf925f','d':'#b9784c','e':'#efc08f'}
def face(bg='#4c93cc',skin='l',hair='short',hc='#5a3d2b',beard=None,bc=None,hat=None,hatc='#8a3b34',wear='toga',wc='#efe6d2',glasses=False,fem=False,wide=1.0,brow=None,mouth='flat'):
    sk=SK[skin]; sk2=shade(sk,.88); bc=bc or hc; hc2=shade(hc,.84); br=brow or hc
    s=C(200,200,200,shade(bg,.82))+C(200,200,168,bg)
    # hair behind the head
    if hair=='long': s+=P("M108 150C96 230 100 300 88 340L160 340L240 340L312 340C300 300 304 230 292 150C280 70 120 70 108 150Z",hc)
    if hair=='wig':
        for x,y,r in [(110,150,36),(96,200,36),(100,250,38),(112,298,36),(290,150,36),(304,200,36),(300,250,38),(288,298,36),(140,104,40),(200,88,44),(260,104,40)]: s+=C(x,y,r,hc)+C(x,y,r*.55,'none',hc2,6)
    if hair=='bob': s+=P("M104 160C100 80 160 60 200 60C250 60 304 90 296 170L304 270C280 286 254 280 250 260L150 260C146 280 120 286 96 270Z",hc)
    if hair=='wild': s+=P("M112 210C70 190 92 150 100 140C76 108 120 84 140 90C140 52 196 56 208 70C240 44 288 66 280 98C318 96 322 140 300 154C330 180 312 214 288 214Z",hc)
    if hair=='bun': s+=C(200,66,34,hc)+C(200,66,18,'none',hc2,6)
    # clothes
    body="M58 400C68 334 118 306 160 300L200 340L240 300C284 306 332 334 342 400Z"
    s+=P("M166 262L234 262L238 318L200 342L162 318Z",sk2)+P(body,wc)
    d=shade(wc,.82)
    if wear=='toga': s+=P("M240 300C232 340 190 372 140 400L96 400C150 370 200 332 222 296Z",d)
    if wear=='cross': s+=P("M160 300L232 400L196 400L142 306Z",'#f4efe4')+P("M240 300L190 372L176 352L222 296Z",'#f4efe4')+P("M240 300L150 400L120 400L222 296Z",d)
    if wear=='suit': s+=P("M164 302L200 400L236 302L200 340Z",'#f6f4ee')+P("M190 336L210 336L216 400L184 400Z",'#8a3b4a')+P("M162 300L200 400L140 340Z",d)+P("M238 300L200 400L260 340Z",d)
    if wear=='cravat': s+=P("M166 300Q200 316 234 300L226 350Q214 340 212 372Q200 360 188 372Q186 340 174 350Z",'#fbfaf6')+P("M182 318Q200 326 218 318",'none','#d8d5cc',5)
    if wear=='collar': s+=P("M160 298L198 318L178 362L132 318Z",'#fbfaf6')+P("M240 298L202 318L222 362L268 318Z",'#fbfaf6')
    if wear=='habit': s+=P("M128 310C150 360 250 360 272 310L300 330C270 400 130 400 100 330Z",'#2f2b33')
    if wear=='dress': s+=P("M150 302Q200 372 250 302L262 308Q200 402 138 308Z",'#f4efe4')
    if wear=='sash': s+=P("M236 300C190 330 150 370 130 400L342 400C336 350 300 310 236 300Z",d)
    # ears and head
    w=90*wide; L,R=200-w,200+w
    for x,dx in ((L+4,-1),(R-4,1)): s+=C(x,190,22,sk2)+C(x+dx*3,190,9,shade(sk,.78))
    head=f"M200 72C{200+62*wide} 72 {R+2} 114 {R} 172C{R-1} 236 {200+50*wide} 288 200 290C{200-50*wide} 288 {L+1} 236 {L} 172C{L-2} 114 {200-62*wide} 72 200 72Z"
    s+=P(head,sk)+P(f"M200 72C{200+62*wide} 72 {R+2} 114 {R} 172C{R-1} 236 {200+50*wide} 288 200 290C{200+66*wide} 250 {200+80*wide} 130 200 72Z",sk2)
    if fem: s+=E(150,216,17,10,'#e98d7f',.5)+E(250,216,17,10,'#e98d7f',.5)
    # hair on top
    if hair in('sides',): s+=P(f"M{L+8} 146C{L-14} 150 {L-18} 180 {L-6} 196C{L-10} 214 {L+4} 226 {L+16} 224C{L+14} 200 {L+18} 176 {L+22} 158C{L+20} 148 {L+14} 144 {L+8} 146Z",hc)+P(f"M{R-8} 146C{R+14} 150 {R+18} 180 {R+6} 196C{R+10} 214 {R-4} 226 {R-16} 224C{R-14} 200 {R-18} 176 {R-22} 158C{R-20} 148 {R-14} 144 {R-8} 146Z",hc)
    if hair=='short': s+=P(f"M{L} 176C{L-10} 80 160 56 204 58C262 60 {R+10} 96 {R} 176C{R-10} 140 {R-18} 120 {R-34} 112C230 130 170 130 {L+34} 112C{L+16} 126 {L+10} 146 {L} 176Z",hc)
    if hair=='curly':
        for x,y in [(114,158),(118,126),(136,100),(162,84),(192,76),(222,80),(250,92),(272,114),(284,142),(288,170),(150,104),(182,96),(214,96),(246,108)]: s+=C(x,y,21,hc)+C(x+3,y-2,9,'none',hc2,5)
    if hair in('long','bob','wild'): s+=P(f"M{L} 170C{L-8} 80 150 58 204 60C260 62 {R+8} 90 {R} 170C{R-18} 118 250 100 214 92C196 122 148 134 {L+14} 132C{L+8} 144 {L+3} 156 {L} 170Z",hc)
    if hair=='bun': s+=P(f"M{L} 180C{L-6} 90 150 72 200 72C250 72 {R+6} 90 {R} 180C{R-14} 126 240 106 204 112C180 108 {L+20} 116 {L} 180Z",hc)
    if hair=='wig': s+=P("M112 150C122 92 160 78 200 78C240 78 278 92 288 150C262 112 232 104 200 116C168 104 138 112 112 150Z",hc)
    if hair=='queue':
        s+=P(f"M{L} 176C{L-10} 78 150 58 200 60C250 58 {R+10} 78 {R} 176C{R-8} 130 250 96 200 104C150 96 {L+8} 130 {L} 176Z",hc)
        for x in (L-2,R+2):
            for y in (168,194): s+=E(x,y,24,13,hc)+P(f"M{x-14} {y}Q{x} {y-7} {x+14} {y}",'none',hc2,4)
    if hair=='bald': s+=E(166,100,26,13,shade(sk,1.3),.9)
    if hair=='sides': s+=E(168,100,26,13,shade(sk,1.3),.9)
    # beard (behind nose and moustache)
    if beard=='full': s+=P("M112 196C108 260 128 300 160 322C170 345 190 352 200 346C215 356 236 340 242 324C274 302 292 260 288 196C268 228 240 224 222 226C212 218 188 218 178 226C158 224 132 228 112 196Z",bc)+P("M242 324C274 302 292 260 288 196C276 214 262 222 252 224C262 264 246 300 214 344C228 346 238 336 242 324Z",shade(bc,.88))
    if beard=='long': s+=P("M116 200C112 270 150 300 164 330C172 372 190 392 200 396C212 392 230 372 236 330C250 300 288 270 284 200C262 232 238 224 222 226C212 218 188 218 178 226C162 224 138 232 116 200Z",bc)+P("M176 290Q184 340 198 372M224 290Q216 340 204 372",'none',shade(bc,.82),5)
    if beard=='short': s+=P(f"M{L+2} 196C{L+6} 262 160 298 200 298C240 298 {R-6} 262 {R-2} 196C262 236 240 228 222 228C212 220 188 220 178 228C160 228 138 236 {L+2} 196Z",bc)
    if beard=='thin': s+=P("M186 270Q190 330 200 378Q210 330 214 270Z",bc)+P("M168 250Q150 290 146 322M232 250Q250 290 254 322",'none',bc,7)
    if beard=='goatee': s+=P("M176 264Q200 254 224 264Q220 300 200 312Q180 300 176 264Z",bc)
    if beard=='mutton': s+=P(f"M{L+2} 170C{L} 240 140 270 162 262C150 240 134 220 {L+22} 168Z",bc)+P(f"M{R-2} 170C{R} 240 260 270 238 262C250 240 266 220 {R-22} 168Z",bc)
    # face
    for x in (163,237):
        s+=E(x,176,9,11,'#2b2320')+C(x+3,172,3,'#fff')
        if fem: s+=P(f"M{x-12} 167Q{x} 158 {x+12} 167",'none','#2b2320',4)
    bw=6 if fem else 11
    bshape={'flat':"M140 156Q162 146 184 156M216 156Q238 146 260 156",'stern':"M140 148Q162 148 184 160M216 160Q238 148 260 148",'wry':"M140 154Q162 144 184 154M216 146Q238 132 262 150"}
    s+=P(bshape.get(mouth,bshape['flat']),'none',br,bw)
    s+=P("M194 172C192 194 180 204 182 216C188 228 197 220 200 224C207 220 216 228 220 216C222 204 212 194 208 172",shade(sk,.84))
    if beard in('full','long'): s+=P("M200 236C182 226 160 236 146 260C168 254 184 260 200 250C216 260 232 254 254 260C240 236 218 226 200 236Z",shade(bc,1.35))
    if beard in('thin','goatee'): s+=P("M200 236Q180 234 158 262Q182 250 200 248Q218 250 242 262Q220 234 200 236Z",bc)
    if beard=='walrus': s+=P("M200 230C166 222 138 244 128 288C152 270 168 284 182 268C190 276 210 276 218 268C232 284 248 270 272 288C262 244 234 222 200 230Z",bc)
    else:
        lip='#c2554f' if fem else '#9c5443'
        y=268 if beard in('full','long') else 252
        s+=P(f"M184 {y}Q200 {y+(12 if mouth=='wry' or fem else 4)} 216 {y-(5 if mouth=='wry' else 0)}",'none',lip,8 if fem else 6)
    if glasses: s+=C(163,176,24,'none','#2b2b33',5)+C(237,176,24,'none','#2b2b33',5)+P(f"M187 172Q200 164 213 172M139 172L{L} 178M261 172L{R} 178",'none','#2b2b33',5)
    # headwear
    h2=shade(hatc,.8)
    if hat=='turban': s+=P("M104 142C94 70 160 40 204 44C262 46 306 80 296 142C250 112 150 112 104 142Z",hatc)+P("M112 122Q190 60 290 112M108 138Q180 104 236 52",'none',h2,7)
    if hat=='scholar': s+=P("M128 112L138 52L262 52L272 112Q200 92 128 112Z",hatc)+P("M126 108Q200 86 274 108L274 130Q200 108 126 130Z",h2)
    if hat=='knot': s+=C(200,62,30,hc)+P("M168 68L232 68L226 84L174 84Z",hatc)+P("M152 58L248 58",'none',h2,8)
    if hat=='cap': s+=P("M112 130C112 60 180 48 210 50C270 54 294 86 290 130C240 104 160 104 112 130Z",hatc)
    if hat=='velvet': s+=P("M104 134C78 76 140 38 206 42C280 38 330 92 296 140C250 100 150 100 104 134Z",hatc)+P("M112 126Q200 82 290 126L292 148Q200 106 108 148Z",h2)+C(286,72,13,h2)
    if hat=='fur': s+=P("M108 128C104 50 170 34 200 34C250 34 298 60 292 128C240 104 160 104 108 128Z",hatc)+P("M100 122Q200 82 300 122L298 146Q200 108 102 146Z",h2)
    if hat=='tonsure': s+=P(f"M{L} 172C{L-8} 100 140 90 150 96C130 116 126 140 {L+18} 176Z",hc)+P(f"M{R} 172C{R+8} 100 260 90 250 96C270 116 274 140 {R-18} 176Z",hc)+P("M140 108Q200 76 260 108Q200 96 140 108Z",hc)
    if hat=='ushnisha':
        s+=C(200,70,36,hc)
        for x,y in [(128,118),(152,100),(178,90),(204,88),(230,92),(254,104),(274,122),(188,60),(212,62),(200,44)]: s+=C(x,y,14,hc)+C(x,y,5,hc2)
        s+=C(200,128,5,'#a9433a')
    if hat=='wreath':
        for x,y,a in [(120,130,-60),(134,108,-45),(154,94,-30),(176,84,-15),(224,84,15),(246,94,30),(266,108,45),(280,130,60)]: s+=f'<ellipse cx="{x}" cy="{y}" rx="18" ry="8" fill="#5f8f4e" transform="rotate({a} {x} {y})"/>'
    return s
W,G,B,K,BL='#e9e9e6','#a9a7a2','#5a3d2b','#2a211d','#c9a064'
PEOPLE=[
('Socrates',dict(skin='m',hair='sides',hc=W,beard='full',mouth='flat',wide=1.02,brow='#f4f4f0')),
('Plato',dict(bg='#7b6fb0',skin='m',hair='short',hc=G,beard='long',wc='#d8c3e0',mouth='stern')),
('Aristotle',dict(bg='#3f9c8f',skin='m',hair='short',hc='#7a5a40',beard='short',wc='#e7d9b8',wide=.96)),
('Confucius',dict(bg='#c96f4a',skin='e',hair='bald',hc=K,beard='long',bc='#4a4644',hat='scholar',hatc='#2f2b33',wear='cross',wc='#7a3b3b')),
('Laozi',dict(bg='#6f9a5a',skin='e',hair='sides',hc=W,beard='long',wear='cross',wc='#c9b58a',brow='#ffffff')),
('Zhuangzi',dict(bg='#d9a23c',skin='e',hair='short',hc=K,beard='thin',hat='knot',hatc='#8a3b34',wear='cross',wc='#5d7f78',mouth='wry')),
('Buddha',dict(bg='#e0a93a',skin='t',hair='short',hc='#2b2f4a',hat='ushnisha',wear='sash',wc='#c9602f',brow='#3a2b22')),
('Nagarjuna',dict(bg='#2f7f86',skin='d',hair='bald',hc=K,wear='sash',wc='#a63d2f')),
('Epicurus',dict(bg='#8a9a4a',skin='m',hair='curly',hc='#8a7a68',beard='full',wc='#efe6d2',wide=.95)),
('Augustine',dict(bg='#8c4f6b',skin='t',hair='short',hc=K,beard='short',hat='cap',hatc='#e9e2cf',wear='habit',wc='#6d5f55')),
('Avicenna',dict(bg='#3a6fa0',skin='t',hair='short',hc=K,beard='full',hat='turban',hatc='#f2efe6',wear='cross',wc='#2f5f4f')),
('Averroes',dict(bg='#b0643c',skin='t',hair='short',hc='#4a3a32',beard='short',hat='turban',hatc='#e8ddc4',wear='cross',wc='#44506e',mouth='stern')),
('Maimonides',dict(bg='#4a6a5a',skin='t',hair='short',hc=K,beard='long',bc='#5a4c44',hat='turban',hatc='#f4f1e8',wear='toga',wc='#8a6a4a')),
('Aquinas',dict(bg='#a8894a',skin='l',hair='bald',hc=B,hat='tonsure',wear='habit',wc='#efece2',wide=1.16)),
('Descartes',dict(bg='#5a6aa0',skin='l',hair='long',hc=K,beard='goatee',wear='collar',wc='#2f2b33',mouth='wry')),
('Spinoza',dict(bg='#4f8a8a',skin='m',hair='long',hc='#241b18',wear='collar',wc='#4a3f45',wide=.92)),
('Hobbes',dict(bg='#7a7f4a',skin='l',hair='sides',hc=W,beard='goatee',wear='collar',wc='#33303a',mouth='stern')),
('Locke',dict(bg='#8f5a4a',skin='l',hair='long',hc='#c9c6bf',wear='cravat',wc='#6a4a3a',wide=.9)),
('Leibniz',dict(bg='#9a4a5a',skin='l',hair='wig',hc='#4a3226',wear='cravat',wc='#3c4a66')),
('Hume',dict(bg='#4a7aa8',skin='l',hair='bald',hc=B,hat='velvet',hatc='#a8433a',wear='cravat',wc='#8a3b34',wide=1.16,mouth='wry')),
('Rousseau',dict(bg='#5f8a5a',skin='l',hair='short',hc='#6a4a32',hat='fur',hatc='#8a6a4a',wear='cravat',wc='#6a4a6a')),
('Kant',dict(bg='#56628a',skin='l',hair='queue',hc='#dedcd6',wear='cravat',wc='#2f5a5a',wide=.9,brow='#8a8478')),
('Wollstonecraft',dict(bg='#b06a7a',skin='l',hair='long',hc='#9a6a42',fem=True,hat='cap',hatc='#3a3540',wear='dress',wc='#3f5a6a')),
('Hegel',dict(bg='#7a6a55',skin='l',hair='sides',hc=G,wear='cravat',wc='#33303a',mouth='stern',wide=1.05)),
('Mill',dict(bg='#3f7f6a',skin='l',hair='sides',hc='#7a5a42',beard='mutton',wear='suit',wc='#2f2b33')),
('Marx',dict(bg='#b5473d',skin='m',hair='wild',hc='#8d8a86',beard='full',bc='#c9c7c2',wear='suit',wc='#33303a',wide=1.04,brow='#3a3330')),
('Nietzsche',dict(bg='#6a5a8a',skin='l',hair='short',hc='#4a3122',beard='walrus',wear='suit',wc='#3a3f4a',mouth='stern')),
('Wittgenstein',dict(bg='#5a7f90',skin='l',hair='curly',hc='#5a4232',wear='collar',wc='#8a7a5a',wide=.9,mouth='stern')),
('Beauvoir',dict(bg='#c98a3c',skin='l',hair='bun',hc='#3a2a22',fem=True,hat='turban',hatc='#a8433a',wear='dress',wc='#2f3f55')),
('Arendt',dict(bg='#4a8a9a',skin='l',hair='bob',hc='#4a3a32',fem=True,wear='dress',wc='#33303a',mouth='wry')),
]
def sheet(out):
    W_=1100;cells=''
    for i,(n,kw) in enumerate(PEOPLE):
        x=15+(i%5)*216;y=15+(i//5)*250
        cells+=f'<svg x="{x}" y="{y}" width="206" height="206" viewBox="0 0 400 400"><clipPath id="c{i}"><circle cx="200" cy="200" r="199"/></clipPath><g clip-path="url(#c{i})">{face(**kw)}</g></svg><text x="{x+103}" y="{y+232}" text-anchor="middle" font-family="sans-serif" font-weight="700" font-size="21" fill="#17191f">{n}</text>'
    H_=15+6*250+5
    with sync_playwright() as p:
        g=p.chromium.launch().new_page(viewport={'width':W_,'height':H_});g.set_content(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{W_}" height="{H_}"><rect width="100%" height="100%" fill="#fff"/>{cells}</svg>');g.screenshot(path=out)
sheet('First thirty portraits.png')
