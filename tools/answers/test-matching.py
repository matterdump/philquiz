#!/usr/bin/env python3
"""How well does the matching find the right person?   python3 tools/answers/test-matching.py   (needs numpy, takes a few minutes)

Hides some of the answers recorded from a philosopher's own work (as if they had been blank, or only their school's usual view), then takes
the quiz as that person, with one answer in five picked at random, and sees where they come in the ranking. It uses real recorded answers
instead of made-up ones. It shows whether the quiz can find someone in its own list, not whether the list is right about them.

  weighted   plain weighted agreement: the scoring before December 30, 2026
  odds       every answer treated as odds; gaps filled by how the person's school answers
  blend      halfway between the two: what the quiz uses (score() and odds() in index.html). Keep the numbers below the same as there

Leaving out the school's usual views altogether was tried in a separate simulation and did much worse: thinly documented people almost
never came up."""
import json,re,collections
from pathlib import Path
import numpy as np
R=Path(__file__).resolve().parents[2]
h=(R/'index.html').read_text();i=h.index('let QS=[')+7
Q=json.loads(re.sub(r',\s*\]',']',h[i:h.index('\n];',i)+2].replace('\n','')))
drop=set(re.findall(r"'(\w+)'",re.search(r"const DROP=new Set\(\[(.*?)\]\)",h)[1]))
ASK=[j for j,q in enumerate(Q) if q[0] not in drop]
P=[p for p in json.loads((R/'philosophers.json').read_text()) if sum(a!='-' for a in p['a'].split(' '))>=3]
WEIGHT={'-':0,'a':.45,'b':.8,'c':1,'d':1,'e':.2,'f':.4}
SURE={'-':0,'a':.25,'b':.8,'c':.93,'d':.95,'e':.1,'f':.5}
SCHOOL={'-':0,'a':.3,'b':1,'c':1,'d':1,'e':0,'f':0}
LEAN,LAPSE,SHRINK=2,.25,8
N,J=len(P),len(ASK);K=np.array([len(Q[j])-2 for j in ASK]);M=K.max();real=np.arange(M)[None]<K[:,None]
G=np.zeros((N,J,M));C=np.full((N,J),'-')
for n,p in enumerate(P):
    a=p['a'].split(' ')
    for x,j in enumerate(ASK):
        if a[j]!='-':
            C[n,x]=a[j][-1]
            for o in a[j][:-1]:G[n,x,min(int(o),K[x])-1]=1/len(a[j][:-1])
T=np.array([p['t'] for p in P]);guess=np.array([bool(p.get('u')) for p in P]);fame=np.array([p.get('k') or 0 for p in P])
table=lambda D,c:np.vectorize(D.get,otypes=[float])(c)
W=table(WEIGHT,C);S=table(SURE,C);H=table(SCHOOL,C)*(~guess)[:,None]
B=np.einsum('ij,ijk->jk',W*(~guess)[:,None],G)+2*real;B/=B.sum(1,keepdims=True)
sums=np.zeros((T.max()+1,J,M));np.add.at(sums,T,H[:,:,None]*G)
own=np.isin(C,list('bcd'));rng=np.random.default_rng(1)

def run(group,hide,rounds):
    idx=np.where(group)[0];place=collections.defaultdict(list)
    for _ in range(rounds):
        for n in idx:
            if guess[n] or own[n].sum()<8:continue
            u=np.full(J,-1)
            for x in np.where(own[n])[0]:u[x]=rng.integers(K[x]) if rng.random()<.2 else rng.choice(np.where(G[n,x]>0)[0])
            keep=[v[n].copy() for v in(G,C,W,S,H)];school=sums[T[n]].copy();sums[T[n]]-=H[n][:,None]*G[n]
            for x in np.where(own[n])[0]:
                if rng.random()>=hide:continue
                G[n,x]=0;C[n,x]='-'
                same=(T==T[n])&(C[:,x]=='a')&~guess;s=G[same,x].sum(0)
                if rng.random()<.46 and s.sum()>0:G[n,x,s.argmax()]=1;C[n,x]='a'
            W[n],S[n],H[n]=table(WEIGHT,C[n]),table(SURE,C[n]),table(SCHOOL,C[n]);sums[T[n]]+=H[n][:,None]*G[n]
            a=np.where(u>=0)[0];w=W[idx][:,a]
            weighted=(w*(G[idx][:,a,u[a]]-B[a,u[a]])).sum(1)/(w.sum(1)+SHRINK)
            q=sums[T[idx]][:,a]-(H[idx][:,a,None]*G[idx][:,a])+LEAN*B[a][None];q/=q.sum(2,keepdims=True)
            s=S[idx][:,a,None];q=(s*G[idx][:,a]+(1-s)*q)[:,np.arange(len(a)),u[a]]
            odds=np.log(((1-LAPSE)*q+LAPSE/K[a])/((1-LAPSE)*B[a,u[a]]+LAPSE/K[a])).mean(1)
            me=np.where(idx==n)[0][0]
            for name,v in(('weighted',weighted),('odds',odds),('blend',(weighted+odds)/2)):
                v=v+fame[idx]*.001;place[name].append((v>v[me]).sum())
            for v,k in zip((G,C,W,S,H),keep):v[n]=k
            sums[T[n]]=school
    for name,v in place.items():
        v=np.array(v);print(f'  {name:9s}',' '.join(f'{100*(v<t).mean():6.0f}%' for t in(1,3,5,10)))

for title,group,rounds in(('Major figures',np.array([p.get('g')==1 and not p.get('u') for p in P]),1),('Living',np.array([bool(p.get('l')) for p in P]),3)):
    for hide in(.3,.7):
        print(f'{title}, {hide:.0%} of their own answers hidden\n             first  top 3  top 5 top 10');run(group,hide,rounds)
