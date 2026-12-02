import json,os,sys,urllib.request as w
A=[i//4 for i in range(32)]
B=[i%4*2+A[i]%2 for i in range(32)]
Q={(A[i],B[i]):i for i in range(32)}
D=1,1,-1,-1
E=-1,1,-1,1
S=[[Q.get((A[i]+D[d],B[i]+E[d]),-1)for d in range(4)]for i in range(32)]
J=[[Q.get((A[i]+2*D[d],B[i]+2*E[d]),-1)for d in range(4)]for i in range(32)]
F=10**5
M=9000
T={}
K={}
N=[0]
U=14000
V=14000,11000,8000
W=0,5,10,16,24,34,48,70
P=0,0,0,0,0,2,4,2,0,4,8,4,0,4,8,4,0,4,8,4,0,4,8,4,0,2,4,2,0,0,0,0
def p(s):
 v=s.split()
 return[(1,2,-1,-2)["bBwW".find(c)]if c!="." else 0 for c in v[0]],1 if v[1]<"c" else -1,int(v[2])
def y(t):
 h=tuple(Q[int(t[i+1])-1,ord(t[i])-97]for i in range(0,len(t),2))
 return h,tuple(Q[(A[a]+A[d])//2,(B[a]+B[d])//2]for a,d in zip(h,h[1:])if abs(A[d]-A[a])>1)
def f(z,s):return(0,1,2,3)if z*z==4 else(0,1)if s>0 else(2,3)
def j(b,s,q,h,c,o):
 z=b[q];v=0
 for d in f(z,s):
  m=S[q][d];l=J[q][d]
  if m>=0 and l>=0 and b[m]*s<0 and b[l]==0:
   v=1;u=b[m];b[m]=0;b[q]=0;b[l]=z
   if z*z==1 and A[l]==(7 if s>0 else 0):o.append((tuple(h+[l]),tuple(c+[m])))
   else:j(b,s,l,h+[l],c+[m],o)
   b[l]=0;b[m]=u;b[q]=z
 if not v and len(h)>1:o.append((tuple(h),tuple(c)))
def g(b,s):
 c=[]
 for i,z in enumerate(b):
  if z*s>0:j(b,s,i,[i],[],c)
 if c:return c,1
 return[((i,S[i][d]),())for i,z in enumerate(b) if z*s>0 for d in f(z,s) if S[i][d]>=0 and b[S[i][d]]==0],0
def a(b,m):
 h,c=m;z=b[h[0]];b[h[0]]=0
 for k in c:b[k]=0
 l=h[-1]
 if z*z==1 and A[l]==(7 if z>0 else 0):z=2 if z>0 else -2
 b[l]=z
 return z
def u(b,m,z,v):
 h,c=m;b[h[-1]]=0
 for k,o in zip(c,v):b[k]=o
 b[h[0]]=z
def e(b):
 s=0;t=0
 for i,z in enumerate(b):
  if z:
   t+=1
   if z>0:s+=(100+W[A[i]]+6*(A[i]==0))if z==1 else 275+P[i]
   else:s-=(100+W[7-A[i]]+6*(A[i]==7))if z==-1 else 275+P[31-i]
 if t<=10:s+=s*(12-t)//40
 return s
class Z(Exception):pass
def o(v,b,s,y=None,h=0):
 k=K.get(h,())
 def d(m):
  q,c=m;z=b[q[0]];n=1 if z*z==1 and A[q[-1]]==(7 if s>0 else 0) else 0
  r=A[q[-1]]-A[q[0]] if s>0 else A[q[0]]-A[q[-1]]
  x=-100 if y is not None and m==y else -50 if m in k else 0
  return -len(c),-n,x,-r
 return sorted(v,key=d)
def s(b,w,d,al,be,h,c):
 if c>=40:return 0
 N[0]+=1
 if N[0]>U:raise Z
 y=(tuple(b),w)
 q=T.get(y)
 r=None
 if q and q[0]>=d:
  v,fl,r=q[1:]
  if fl==0:return v
  if fl==1 and v>al:al=v
  elif fl==2 and v<be:be=v
  if al>=be:return v
 v2,cp=g(b,w)
 if not v2:return -M+h
 if d==0 and not cp:
  v=e(b)*w
  T[y]=0,v,0,None
  return v
 bs=-F;bm=None;ao=al
 for m in o(v2,b,w,r,h):
  h2,c2=m;z=b[h2[0]];cv=[b[k] for k in c2]
  a(b,m)
  v=-s(b,-w,d-1 if d>0 else 0,-be,-al,h+1,0 if c2 else c+1)
  u(b,m,z,cv)
  if v>bs:bs=v;bm=m
  if bs>al:al=bs
  if al>=be:break
 fl=2 if bs<=ao else 1 if bs>=be else 0
 if bs>=be and not cp and bm:
  k=K.setdefault(h,[])
  if bm not in k:
   k.insert(0,bm);del k[2:]
 if abs(bs)<M-200:
  T[y]=d,bs,fl,bm
  if len(T)>300000:T.clear()
 return bs
def h(b,w,l,c=0,gm=1):
 global U
 U=V[min((gm-1)//8,2)]
 if len(l)==1:return l[0]
 bt=l[0]
 for d in range(2,13,2):
  N[0]=0
  try:
   sc=[]
   for t2 in l:
    m=y(t2);h2=m[0];z=b[h2[0]];cv=[b[k] for k in m[1]]
    a(b,m)
    val=-s(b,-w,d-1,-F,F,1,0 if m[1] else c+1)
    u(b,m,z,cv)
    sc.append((val,t2))
   bt=max(sc,key=lambda z:z[0])[1]
  except Z:break
 return bt
I=os.getenv("MAKEFUN_ENV_URL")or sys.exit("e")
def R(pa,bo):
 rq=w.Request(I+pa,json.dumps(bo).encode(),{"content-type":"application/json"})
 try:
  with w.urlopen(rq) as rs:return json.load(rs)
 except w.HTTPError as ex:return{"E":ex.code,"B":ex.read().decode(errors="replace")}
while True:
 G=R("/game",{})
 if G.get("status")=="done":break
 if "E" in G:sys.exit("game")
 while G.get("status")=="your_move":
  b,sd,nc=p(G["position"])
  L=G["legal_moves"]
  mv=h(b,sd,L,nc,G["game"])
  G2=R("/move",{"game":G["game"],"move":mv})
  if "E" in G2:
   ok=0
   for al in L:
    if al==mv:continue
    G2=R("/move",{"game":G["game"],"move":al})
    if "E" not in G2:ok=1;break
   if not ok:sys.exit("refused")
  G=G2
 print("game",G['game'],G.get('outcome'),G.get('reason'))
print("done",G.get('wins'),G.get('draws'),G.get('losses'))
