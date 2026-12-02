import json,os,sys,urllib.request as R
A=[i//4 for i in range(32)]
B=[(i%4)*2+A[i]%2 for i in range(32)]
Q={(A[i],B[i]):i for i in range(32)}
C=[[Q.get((A[i]+(1,1,-1,-1)[d],B[i]+(-1,1,-1,1)[d]),-1) for d in range(4)] for i in range(32)]
D=[[C[C[i][d]][d] if C[i][d]>=0 else -1 for d in range(4)] for i in range(32)]
M=(0,5,10,16,24,34,48,70)
G=(0,0,0,0,0,2,4,2,0,4,8,4,0,4,8,4,0,4,8,4,0,4,8,4,0,2,4,2,0,0,0,0)
V1=[100+M[A[i]]+(6 if A[i]==0 else 0) for i in range(32)]
V2=[275+G[i] for i in range(32)]
I=10**5
H=9000
U=(14000,11000,8000)
T={}
K={}
N=[0]
class X(Exception):pass
def p(s):
 w=s.split();b=[0]*32
 for i,c in enumerate(w[0]):b[i]={'.':0,'b':1,'B':2,'w':-1,'W':-2}[c]
 return b,1 if w[1]=='b' else -1,int(w[2]) if len(w)>2 else 0
def h(s):return Q[int(s[1])-1,ord(s[0])-97]
def m(s):
 v=tuple(h(s[i:i+2]) for i in range(0,len(s),2));c=[]
 for x,y in zip(v,v[1:]):
  if abs(A[y]-A[x])==2:c.append(Q[(A[x]+A[y])//2,(B[x]+B[y])//2])
 return v,tuple(c)
def t(v):return ''.join('abcdefgh'[B[i]]+str(A[i]+1) for i in v)
def j(b,s,q,v,c,o):
 z=b[q];k=0
 for d in((0,1,2,3) if abs(z)==2 else(0,1) if s>0 else(2,3)):
  x=C[q][d];y=D[q][d]
  if x>=0 and y>=0 and b[x]*s<0 and b[y]==0:
   k=1;w=b[x];b[x]=0;b[q]=0;b[y]=z
   if abs(z)==1 and((s>0 and A[y]==7)or(s<0 and A[y]==0)):o.append((v+(y,),c+(x,)))
   else:j(b,s,y,v+(y,),c+(x,),o)
   b[y]=0;b[x]=w;b[q]=z
 if not k and len(v)>1:o.append((v,c))
def g(b,s):
 c=[]
 for i,z in enumerate(b):
  if z*s>0:j(b,s,i,(i,),(),c)
 if c:return c,1
 q=[]
 for i,z in enumerate(b):
  if z*s>0:
   for d in((0,1,2,3) if abs(z)==2 else(0,1) if s>0 else(2,3)):
    x=C[i][d]
    if x>=0 and b[x]==0:q.append(((i,x),()))
 return q,0
def a(b,v):
 w=v[0];z=b[w[0]];b[w[0]]=0
 for x in v[1]:b[x]=0
 y=w[-1]
 if abs(z)==1 and((z>0 and A[y]==7)or(z<0 and A[y]==0)):z=2 if z>0 else -2
 b[y]=z
def u(b,v,z,c):
 w=v[0];b[w[-1]]=0
 for x,y in zip(v[1],c):b[x]=y
 b[w[0]]=z
def e(b):
 s=0;k=0
 for i,z in enumerate(b):
  if z:
   k+=1
   s+=V1[i] if z==1 else V2[i] if z==2 else -V1[31-i] if z==-1 else -V2[31-i]
 if k<=10:s+=s*(12-k)//40
 return s
def O(v,b,s,S,y):
 q=K.get(y,())
 return sorted(v,key=lambda z:(-len(z[1]),-((abs(b[z[0][0]])==1)and A[z[0][-1]]==(7 if s>0 else 0)),-100 if z==S else -50 if z in q else 0,-(A[z[0][-1]]-A[z[0][0]])*s))
def n(b,s,d,l,r,y,c):
 if c>=40:return 0
 N[0]+=1
 if N[0]>V:raise X
 k=(tuple(b),s);E=T.get(k);S=None
 if E and E[0]>=d:
  _,x,F,S=E
  if F==0:return x
  if F==1 and x>l:l=x
  elif F==2 and x<r:r=x
  if l>=r:return x
 v,W=g(b,s)
 if not v:return -H+y
 if d==0 and not W:
  x=e(b)*s;T[k]=(0,x,0,None);return x
 x=-I;Y=None;L=l
 for z in O(v,b,s,S,y):
  w=z[0];q0=b[w[0]];cv=[b[cc] for cc in z[1]]
  a(b,z)
  R=-n(b,-s,d-1 if d>0 else 0,-r,-l,y+1,0 if z[1] else c+1)
  u(b,z,q0,cv)
  if R>x:x=R;Y=z
  if x>l:l=x
  if l>=r:break
 F=2 if x<=L else 1 if x>=r else 0
 if x>=r and not W and Y:
  q=K.setdefault(y,[])
  if Y not in q:q.insert(0,Y);del q[2:]
 if abs(x)<H-200:
  T[k]=(d,x,F,Y)
  if len(T)>3e5:T.clear()
 return x
def f(b,s,v,c,w=1):
 global V
 V=U[min((w-1)//8,2)]
 z=[m(x) for x in v];Y=v[0]
 for d in(2,4,6,8,10,12):
  N[0]=0
  try:
   R0=-I;Y0=Y
   for q,x in zip(z,v):
    w0=b[q[0][0]];cv=[b[cc] for cc in q[1]]
    a(b,q)
    R=-n(b,-s,d-1,-I,I,1,0 if q[1] else c+1)
    u(b,q,w0,cv)
    if R>R0:R0=R;Y0=x
   Y=Y0
  except X:break
 return Y
def P(y,v):
 q=R.Request(E0+y,data=json.dumps(v).encode(),headers={'content-type':'application/json'})
 try:
  with R.urlopen(q) as z:return json.load(z)
 except Exception as z:return{'E':getattr(z,'code',0),'B':str(z)}
E0=os.environ['MAKEFUN_ENV_URL']
while True:
 Z=P('/game',{})
 if Z.get('status')=='done':break
 if 'E' in Z:sys.exit(Z)
 while Z.get('status')=='your_move':
  b,s,c=p(Z['position']);v=Z['legal_moves'];Y=f(b,s,v,c,Z['game'])
  Y2=P('/move',{'game':Z['game'],'move':Y})
  if 'E' in Y2:
   for x in v:
    if x!=Y:
     Y2=P('/move',{'game':Z['game'],'move':x})
     if 'E' not in Y2:break
   else:sys.exit(Y2)
  Z=Y2
 print(Z,file=sys.stderr)
print(Z,file=sys.stderr)
