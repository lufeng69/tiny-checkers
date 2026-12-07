import json as j,os,urllib.request as u
D=(1,1,-1,-1);F=(-1,1,-1,1)
S=[]
for q in range(32):
 r=q//4;f=q%4*2+r%2
 for d in range(4):
  a=r+D[d];b=f+F[d];S+=[a*4+b//2 if 0<=a<8 and 0<=b<8 else -1]
T=[S[S[i]*4+i%4]if S[i]>=0 else-1 for i in range(128)]
M=100000;G=250;N=15000
P=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
Q=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
E={};n=[0];X=[0];L=[0]
Z=[[0,0]for _ in range(128)];H=[0]*2048
def e(B,W,K):
 m=p=c=0
 for x,s in((B,1),(W,-1)):
  while x:
   y=x&-x;q=y.bit_length()-1;x^=y;c+=1;z=q if s>0 else 31-q
   if K>>q&1:m+=s*G;p+=s*Q[z]
   else:m+=s*100;p+=s*P[z]
 return m+p+m*(24-c)//96
def A(m,v,f,t,x,w):
 k=(f,t,x)
 if k not in v:v.add(k);m.append((f,t,x,w))
def Y(s,q,k,a,b,o,t,x,c,m,v):
 y=0
 for d in range(a,b+1):
  l=T[q*4+d]
  if l<0 or o>>l&1:continue
  z=S[q*4+d]
  if not t>>z&1:continue
  y=1;u=1<<z;w=x|u
  if not k and c>>l&1:A(m,v,s,l,w,1)
  else:Y(s,l,k,a,b,o&~u,t&~u,w,c,m,v)
 if not y and x:A(m,v,s,q,x,0)
def g(B,W,K,d):
 u=B if d==0 else W;t=W if d==0 else B;o=B|W;c=15<<28*(1-d);m=[];v=set();x=u;q2=[]
 while x:
  y=x&-x;q=y.bit_length()-1;x^=y;k=K>>q&1
  a=2 if d and not k else 0;b=3 if k or d else 1
  Y(q,q,k,a,b,o&~y,t,0,c,m,v)
  for z in range(a,b+1):
   w=S[q*4+z]
   if w>=0 and not o>>w&1:q2.append((q,w,0,not k and c>>w&1))
 return m if m else q2
def m(B,W,K,d,v):
 f,t,x,w=v
 if d==0:B=B^1<<f|1<<t;W&=~x
 else:W=W^1<<f|1<<t;B&=~x
 k=K>>f&1;K&=~x
 if k:K=K^1<<f|1<<t
 elif w:K|=1<<t
 return B,W,K
def f(B,W,K,d,q,p,h,a,b,y):
 n[0]+=1
 if L[0] and n[0]>=N:X[0]=1;return 0
 if X[0]:return 0
 if q>=40:return 0
 z=g(B,W,K,d)
 if not z:return -M+y
 if p>=400:return 0
 c=z[0][2]!=0
 if h<=0 and not c:
  v=e(B,W,K);return v if d==0 else -v
 k=(B,W,K,d,q,p if p>350 else 0)
 t=E.get(k);v=None
 if t and t[0]>=h:
  s=t[1]
  if s>M-128:s-=y
  elif s<-M+128:s+=y
  if t[2]==1 or t[2]==2 and s>=b or t[2]==3 and s<=a:return s
  v=t[3]
 w=[]
 for mv in z:
  i1,i2,x,w2=mv
  if v and mv[0]==v[0] and mv[1]==v[1] and mv[2]==v[2]:s=1000000
  elif x:s=10000+x.bit_count()*100+(x&K).bit_count()*50+(500 if w2 else 0)
  elif w2:s=500
  elif Z[y][0]==mv:s=400
  elif Z[y][1]==mv:s=300
  else:s=H[d*1024+i1*32+i2]
  w.append((-s,mv))
 w.sort()
 B0=a;B1=-M-1;B2=z[0]
 for _,mv in w:
  B3,W3,K3=m(B,W,K,d,mv)
  s=-f(B3,W3,K3,d^1,0 if mv[2] else q+1,p+1,h-1,-b,-B0,y+1)
  if X[0]:return 0
  if s>B1:B1=s;B2=mv
  if s>B0:B0=s
  if B0>=b:
   if not mv[2] and not mv[3]:
    if Z[y][0]!=mv:Z[y][1]=Z[y][0];Z[y][0]=mv
    H[d*1024+mv[0]*32+mv[1]]+=h*h+1
   break
 if len(E)>400000:E.clear()
 fl=3 if B1<=a else 2 if B1>=b else 1
 sv=B1+y if B1>M-128 else B1-y if B1<-M+128 else B1
 E[k]=(h,sv,fl,B2)
 return B1
def o(s):return (ord(s[1])-49)*4+((ord(s[0])-97)>>1)
def R(B,W,K,d,q,p,v):
 z=g(B,W,K,d)
 if not z:return None
 o2={}
 for s in v:
  w=[o(s[i:i+2])for i in range(0,len(s),2)]
  x=0
  for a,b in zip(w,w[1:]):
   for dd in range(4):
    if T[a*4+dd]==b:x|=1<<S[a*4+dd]
  o2[(w[0],w[-1],x)]=s
 if len(z)==1:return o2.get((z[0][0],z[0][1],z[0][2]),v[0])
 w=[(0,y)for y in z];B2=z[0];n[0]=0;X[0]=0;L[0]=0;h=1
 while 1:
  a=-M-1;u2=[]
  for _,y in w:
   B3,W3,K3=m(B,W,K,d,y)
   s=-f(B3,W3,K3,d^1,0 if y[2] else q+1,p+1,h-1,-M-1,-a,1)
   if X[0]:break
   u2.append((-s,y))
   if s>a:a=s
  else:
   u2.sort();w=u2;B2=w[0][1];L[0]=1
   if -w[0][0]>=M-128:break
   h+=1
   if h>64:break
   continue
  break
 return o2.get((B2[0],B2[1],B2[2]),v[0])
def V(s):
 z=s.split();B=W=K=0
 for i,c in enumerate(z[0]):
  if c in 'bB':B|=1<<i
  if c in 'wW':W|=1<<i
  if c in 'BW':K|=1<<i
 return B,W,K,0 if z[1]=='b' else 1,int(z[2])
def p(h,b):
 r=u.Request(os.environ['MAKEFUN_ENV_URL']+h,data=j.dumps(b).encode(),headers={'content-type':'application/json'})
 with u.urlopen(r) as v:return j.load(v)
while 1:
 g2=p('/game',{})
 if g2['status']=='done':break
 while g2['status']=='your_move':
  B,W,K,d,q=V(g2['position'])
  v=R(B,W,K,d,q,g2['plies'],g2['legal_moves'])
  if v is None:v=g2['legal_moves'][0]
  g2=p('/move',{'game':g2['game'],'move':v})
