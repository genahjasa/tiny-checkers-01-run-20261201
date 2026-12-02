import json,os,sys,urllib.request as H
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
A=[i//4 for i in range(32)];B=[(i%4)*2+(i//4)%2 for i in range(32)]
Q={(A[i],B[i]):i for i in range(32)};D=((1,-1),(1,1),(-1,-1),(-1,1))
S=[[Q.get((A[i]+D[d][0],B[i]+D[d][1]),-1) for d in range(4)] for i in range(32)]
J=[[S[S[i][d]][d] if S[i][d]>=0 else-1 for d in range(4)] for i in range(32)]
I=100000;M=9000;Y=(14000,11000,8000);G=14000;T={};K={};N=[0]
V=(6,5,10,16,24,34,48,70)
W="00000242048404840484048402420000"
def q(s):
 f=ord(s[0])-97;r=int(s[1])-1;return Q[(r,f)]
def w(p):
 z=p.split();b=[0]*32
 for i,c in enumerate(z[0]):b[i]={".":0,"b":1,"B":2,"w":-1,"W":-2}[c]
 return b,1 if z[1]=="b" else-1,int(z[2])
def m(t):
 p=tuple(q(t[i:i+2]) for i in range(0,len(t),2));c=[]
 for a,b in zip(p,p[1:]):
  if abs(A[b]-A[a])==2:c.append(Q[((A[a]+A[b])//2,(B[a]+B[b])//2)])
 return p,tuple(c)
def d(p,s):return(0,1,2,3) if abs(p)==2 else((0,1) if s>0 else(2,3))
def k(i,s):return(s>0 and A[i]==7)or(s<0 and A[i]==0)
def j(b,s,i,p,c,o):
 v=b[i];z=0
 for h in d(v,s):
  a=S[i][h];l=J[i][h]
  if a>=0 and l>=0 and b[a]*s<0 and b[l]==0:
   z=1;x=b[a];b[a]=0;b[i]=0;b[l]=v
   if abs(v)==1 and k(l,s):o.append((tuple(p+[l]),tuple(c+[a])))
   else:j(b,s,l,p+[l],c+[a],o)
   b[l]=0;b[a]=x;b[i]=v
 if not z and len(p)>1:o.append((tuple(p),tuple(c)))
def g(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:j(b,s,i,[i],[],c)
 if c:return c,1
 o=[]
 for i,p in enumerate(b):
  if p*s>0:
   for h in d(p,s):
    y=S[i][h]
    if y>=0 and b[y]==0:o.append(((i,y),()))
 return o,0
def a(b,v):
 p,c=v;f=b[p[0]];b[p[0]]=0
 for y in c:b[y]=0
 l=p[-1]
 if abs(f)==1 and k(l,f):f=2 if f>0 else-2
 b[l]=f
def u(b,v,f,z):
 p,c=v;b[p[-1]]=0
 for y,h in zip(c,z):b[y]=h
 b[p[0]]=f
def e(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   if p==1:s+=100+V[A[i]]
   elif p==2:s+=275+int(W[i])
   elif p==-1:s-=100+V[7-A[i]]
   else:s-=275+int(W[31-i])
 if n<=10:s+=s*(12-n)//40
 return s
class X(Exception):pass
def o(v,b,s,y,p):
 kl=K.get(p,())
 def r(z):
  ph,cc=z;f=b[ph[0]];cw=0
  if abs(f)==1:
   la=ph[-1]
   if k(la,s):cw=1
  av=A[ph[-1]]-A[ph[0]] if s>0 else A[ph[0]]-A[ph[-1]]
  bo=-100 if y is not None and z==y else(-50 if z in kl else 0)
  return(-len(cc),-cw,bo,-av)
 return sorted(v,key=r)
def x(b,s,D,l,h,p,nc):
 if nc>=40:return 0
 N[0]+=1
 if N[0]>G:raise X
 k=(tuple(b),s);z=T.get(k);y=None
 if z and z[0]>=D:
  v,fl,y=z[1],z[2],z[3]
  if fl==0:return v
  if fl==1 and v>l:l=v
  elif fl==2 and v<h:h=v
  if l>=h:return v
 v,cp=g(b,s)
 if not v:return-M+p
 if D==0 and not cp:
  r=e(b)*s;T[k]=(0,r,0,None);return r
 bv=-I;bm=None;l0=l
 for mv in o(v,b,s,y,p):
  ph,cc=mv;f=b[ph[0]];zv=[b[c] for c in cc];a(b,mv)
  vl=-x(b,-s,D-1 if D>0 else 0,-h,-l,p+1,0 if cc else nc+1)
  u(b,mv,f,zv)
  if vl>bv:bv,bm=vl,mv
  if bv>l:l=bv
  if l>=h:break
 if bv<=l0:fl=2
 elif bv>=h:fl=1
 else:fl=0
 if bv>=h and not cp and bm is not None:
  kl=K.setdefault(p,[])
  if bm not in kl:kl.insert(0,bm);del kl[2:]
 if abs(bv)<M-200:
  T[k]=(D,bv,fl,bm)
  if len(T)>300000:T.clear()
 return bv
def C(b,s,L,nc=0,gm=1):
 global G
 G=Y[min((gm-1)//8,2)]
 if len(L)==1:return L[0]
 v=[m(t) for t in L];r=L[0]
 for D in(2,4,6,8,10,12):
  N[0]=0
  try:
   sc=[]
   for mv,tx in zip(v,L):
    ph=mv[0];f=b[ph[0]];zv=[b[c] for c in mv[1]];a(b,mv)
    vl=-x(b,-s,D-1,-I,I,1,0 if mv[1] else nc+1)
    u(b,mv,f,zv);sc.append((vl,tx))
   sc.sort(key=lambda q:-q[0]);r=sc[0][1]
  except X:break
 return r
def P(p,y):
 r=H.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with H.urlopen(r) as z:return json.load(z)
 except Exception as z:return{"E":getattr(z,"code",0),"B":str(z)}
while True:
 Z=P("/game",{})
 if Z.get("status")=="done":break
 if "E" in Z:sys.exit(f"/game: HTTP {Z['E']} {Z['B']}")
 while Z.get("status")=="your_move":
  b,s,nc=w(Z["position"]);L=Z["legal_moves"];v=C(b,s,L,nc,Z["game"])
  Z=P("/move",{"game":Z["game"],"move":v})
  if "E" in Z:Z=P("/game",{})
print("done",Z.get('wins'),Z.get('draws'),Z.get('losses'),file=sys.stderr)
