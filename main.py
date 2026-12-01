import os,urllib.request,json
F=[];R=[]
for r in range(8):
 for c in range(4):F.append(2*c+(r&1));R.append(r)
NB=[]
for i in range(32):
 o=[]
 for dr in(-1,1):
  for df in(-1,1):
   x=F[i]+df;y=R[i]+dr
   if 0<=x<8 and 0<=y<8:o.append(y*4+(x-(y&1))//2)
 NB.append(o)
M={'.':0,'b':1,'B':2,'w':-1,'W':-2}
TT={};HS=set();N=[0];TOT=[0];BG=30000;BT=60000000
class X(Exception):pass
def P(t):
 a,s,_=t.split();return tuple(M[c] for c in a),1 if s=='b' else-1
def jp(B,i,p,q,o):
 e=False
 for j in NB[i]:
  if abs(p)==1 and(R[j]-R[i])*p<=0:continue
  v=B[j]
  if v and v*p<0:
   dr=R[j]-R[i];df=F[j]-F[i];x=F[j]+df;y=R[j]+dr
   if 0<=x<8 and 0<=y<8:
    k=y*4+(x-(y&1))//2
    if B[k]==0:
     C=list(B);C[j]=0;C[i]=0;C[k]=p
     if abs(p)==1 and(y==7 if p>0 else y==0):C[k]=p*2;o.append(q+[k]);e=True;continue
     e=True;jp(C,k,p,q+[k],o)
 if not e and len(q)>1:o.append(q)
def G(B,s):
 c=[]
 for i,p in enumerate(B):
  if p*s>0:jp(B,i,p,[i],c)
 if c:return c
 m=[]
 for i,p in enumerate(B):
  if p*s>0:
   for j in NB[i]:
    if B[j]==0 and(abs(p)==2 or(R[j]-R[i])*s>0):m.append([i,j])
 return m
def A(B,m):
 C=list(B);p=C[m[0]];C[m[0]]=0
 for a,b in zip(m,m[1:]):
  if abs(F[b]-F[a])==2:
   rm=(R[a]+R[b])//2;fm=(F[a]+F[b])//2;C[rm*4+(fm-(rm&1))//2]=0
 C[m[-1]]=p
 if abs(p)==1 and(R[m[-1]]==7 if p>0 else R[m[-1]]==0):C[m[-1]]=p*2
 return tuple(C)
def E(B):
 e=0;n=0
 for i,p in enumerate(B):
  if p:
   n+=1;v=100 if abs(p)==1 else 130
   if abs(p)==1:v+=(R[i] if p>0 else 7-R[i])*5
   else:v+=3-max(abs(2*F[i]-7),abs(2*R[i]-7))//2
   e+=v if p>0 else-v
 return e+(e*(24-n)//64 if n<24 else 0)
def Q(B,s,a,b):
 N[0]+=1;TOT[0]+=1
 if N[0]>BG:raise X
 e=E(B)*s
 if e>=b:return b
 if e>a:a=e
 for m in G(B,s):
  if abs(F[m[1]]-F[m[0]])==2:
   v=-Q(A(B,m),-s,-b,-a)
   if v>=b:return b
   if v>a:a=v
 return a
def S(B,s,d,a,b,pl):
 N[0]+=1;TOT[0]+=1
 if N[0]>BG:raise X
 if d<=0:return Q(B,s,a,b)
 k=(B,s);t=TT.get(k)
 if t and t[0]>=d:
  if t[1]==0:return t[2]
  if t[1]==1 and t[2]>=b:return t[2]
  if t[1]==2 and t[2]<=a:return t[2]
 ms=G(B,s)
 if not ms:return-10000+pl
 if t and t[3] in ms:ms=[t[3]]+[m for m in ms if m!=t[3]]
 ms.sort(key=lambda m:(-len(m),-(R[m[-1]]==7 if s>0 else R[m[-1]]==0)))
 bv=-10**9;bm=ms[0];ao=a
 for m in ms:
  v=-S(A(B,m),-s,d-1,-b,-a,pl+1)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=b:break
 TT[k]=(d,2 if bv<=ao else 1 if bv>=b else 0,bv,bm)
 return bv
def V(B,s):
 ms=G(B,s)
 if len(ms)==1:return ms[0]
 bm=ms[0];mx=2 if TOT[0]>=BT else 14;d=2
 while d<=mx:
  N[0]=0
  try:
   bv=-10**9;bb=bm
   for m in ms:
    C=A(B,m);v=-S(C,-s,d-1,-10**9,10**9,1)
    if(C,-s)in HS:v-=50
    if v>bv:bv=v;bb=m
   bm=bb
  except X:break
  d+=2
 return bm
def main():
 U=os.environ.get('MAKEFUN_ENV_URL','http://127.0.0.1:18081')
 def call(r,o):
  q=urllib.request.Request(U+r,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
  with urllib.request.urlopen(q,timeout=30)as x:return json.load(x)
 while 1:
  g=call('/game',{})
  if g.get('status')=='done':break
  HS.clear()
  while g.get('status')=='your_move':
   B,s=P(g['position']);HS.add((B,s));m=V(B,s);HS.add((A(B,m),-s))
   g=call('/move',{'game':g['game'],'move':''.join(chr(97+F[i])+str(R[i]+1)for i in m)})
if __name__=='__main__':main()
