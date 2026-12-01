import os,json,urllib.request as u
R=[i//4 for i in range(32)]
F=[(i%4)*2+(i//4)%2 for i in range(32)]
NB=[]
for i in range(32):
 n=[]
 for dr in(-1,1):
  for df in(-1,1):
   r,f=R[i]+dr,F[i]+df
   if 0<=r<8 and 0<=f<8 and(r+f)%2==0:n.append(r*4+(f-(r%2))//2)
 NB.append(n)
L={}
for i in range(32):
 for dr in(-1,1):
  for df in(-1,1):
   r,f=R[i]+dr,F[i]+df
   L[(i,dr,df)]=r*4+(f-(r%2))//2 if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else -1
def D(p,s):
 return((-1,-1),(-1,1),(1,-1),(1,1))if p==2 or p==-2 else((1,-1),(1,1))if s>0 else((-1,-1),(-1,1))
def C(B,i,s,path,out):
 p=B[i];j=False
 for dr,df in D(p,s):
  k=L[(i,dr,df)]
  if k<0 or B[k]==0 or(B[k]>0)==(s>0):continue
  m=L[(k,dr,df)]
  if m<0 or B[m]!=0:continue
  x=B[k];q=B[i];B[i]=0;B[k]=0;B[m]=q
  if(q==1 and R[m]==7)or(q==-1 and R[m]==0):
   B[m]=2 if q>0 else-2;out.append(path+[m])
  else:C(B,m,s,path+[m],out)
  j=True;B[i]=q;B[k]=x;B[m]=0
 if not j and len(path)>1:out.append(path)
def G(B,s):
 o=[]
 for i in range(32):
  if B[i]!=0 and(B[i]>0)==(s>0):C(B,i,s,[i],o)
 if o:return o
 t=[]
 for i in range(32):
  if B[i]!=0 and(B[i]>0)==(s>0):
   for dr,df in D(B[i],s):
    k=L[(i,dr,df)]
    if k>=0 and B[k]==0:t.append([i,k])
 return t
def A(B,mv):
 B=list(B);p=B[mv[0]]
 for a,b in zip(mv,mv[1:]):
  if abs(R[b]-R[a])==2:B[L[(a,(R[b]-R[a])//2,(F[b]-F[a])//2)]]=0
  B[a]=0
 B[mv[-1]]=p
 if p==1 and R[mv[-1]]==7:B[mv[-1]]=2
 if p==-1 and R[mv[-1]]==0:B[mv[-1]]=-2
 return B
M=[0,2,4,7,10,14,19,26]
K=[0,1,2,3,3,2,1,0]
def E(B):
 t=0
 for i in range(32):
  p=B[i]
  if p==1:t+=100+M[R[i]]*2
  elif p==-1:t-=100+M[7-R[i]]*2
  elif p==2:t+=178+K[F[i]]*2
  elif p==-2:t-=178+K[F[i]]*2
 return t
N=[0];BG=30000;TT={};TOT=[0];BT=60000000;HS=set()
class X(Exception):pass
def Q(B,s,a,b,pl):
 N[0]+=1;TOT[0]+=1
 if N[0]>BG:raise X
 v=E(B)*s
 if v>=b:return b
 if v>a:a=v
 if pl>24:return a
 ms=G(B,s);cs=[m for m in ms if len(m)>2 or abs(R[m[1]]-R[m[0]])==2]
 if not cs:return a
 for m in cs:
  v=-Q(A(B,m),-s,-b,-a,pl+1)
  if v>=b:return b
  if v>a:a=v
 return a
def S(B,s,d,a,b,pl):
 N[0]+=1;TOT[0]+=1
 if N[0]>BG:raise X
 if d<=0:return Q(B,s,a,b,0)
 k=(tuple(B),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=b:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ms=G(B,s)
 if not ms:return-100000+pl
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 else:ms.sort(key=lambda m:(-(len(m)>2 or abs(R[m[1]]-R[m[0]])==2),-(R[m[-1]]==7 or R[m[-1]]==0)))
 bt,fl,bm=-10**9,2,ms[0];ao=a
 for m in ms:
  v=-S(A(B,m),-s,d-1,-b,-a,pl+1)
  if v>bt:bt,bm=v,m
  if v>a:a=v
  if a>=b:fl=1;break
 else:fl=2 if bt<=ao else 0
 if len(TT)<200000:TT[k]=(d,bt,fl,bm)
 return bt
def V(B,s):
 ms=G(B,s)
 if len(ms)==1:return ms[0]
 bm=ms[0]
 for d in(2,4,6,8,10,12,14):
  if TOT[0]>BT and d>2:break
  N[0]=0
  try:
   bv=-10**9;best=None
   for m in ms:
    nb=A(B,m);v=-S(nb,-s,d-1,-10**9,10**9,1)
    if (tuple(nb),-s)in HS:v-=50
    if v>bv:bv,best=v,m
   bm=best
  except X:break
 return bm
def P(pos):
 q=pos.split();B=[0]*32
 for i,c in enumerate(q[0]):B[i]={"b":1,"B":2,"w":-1,"W":-2}.get(c,0)
 return B,1 if q[1]=="b" else-1
def H(r,o):
 q=u.Request(os.environ["MAKEFUN_ENV_URL"]+r,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})
 with u.urlopen(q,timeout=30) as z:return json.load(z)
def main():
 while True:
  g=H("/game",{});HS.clear()
  if g.get("status")=="done":return
  while g.get("status")=="your_move":
   B,s=P(g["position"]);HS.add((tuple(B),s));mv=V(B,s);HS.add((tuple(A(B,mv)),-s))
   try:g=H("/move",{"game":g["game"],"move":"".join(chr(97+F[i])+str(R[i]+1)for i in mv)})
   except Exception:
    lm=g.get("legal_moves") or[]
    if not lm:return
    g=H("/move",{"game":g["game"],"move":lm[0]})
if __name__=="__main__":main()
