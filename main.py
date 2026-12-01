import os,json,http.client as C,urllib.parse as U
P=(0,0,0,0,2,2,2,2,4,5,5,4,7,8,8,7,11,13,13,11,17,19,19,17,26,28,28,26,0,0,0,0)
K=(0,1,1,0,1,3,3,1,2,5,5,2,3,7,7,3,3,7,7,3,2,5,5,2,1,3,3,1,0,1,1,0)
F=('aceg','bdfh')
def N(i):
 r=i//4+1;return F[~r&1][i%4]+str(r)
def I(a,b):return(a-1)*4+(b//2 if a&1 else(b-1)//2)
S=[];J=[]
for i in range(32):
 r=i//4+1;c=2*(i%4)+((i//4)&1);s=[];j=[]
 for d in(1,-1):
  for e in(1,-1):
   a,b=r+d,c+e
   if 1<=a<=8 and 0<=b<=7 and(a+b)%2:s.append((I(a,b),d))
   a,b=r+2*d,c+2*e
   if 1<=a<=8 and 0<=b<=7 and(a+b)%2:j.append((I(r+d,c+e),I(a,b),d))
 S.append(s);J.append(j)
B=32000;T={};H={};L={};D=[0]
class X(Exception):pass
def V(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   if p==1:t+=100+P[i]
   elif p==2:t+=175+K[i]
   elif p==-1:t-=100+P[31-i]
   else:t-=175+K[31-i]
 return(t+t*(24-n)//40)*s
def f(b,i,p,s,h,c,o):
 v=0
 for m,l,d in J[i]:
  if b[m]*s<0 and b[l]==0 and(abs(p)==2 or d==s):
   q=l//4+1
   if abs(p)==1 and q==(8 if s>0 else 1):o.append((h+(l,),c+(m,)));v=1;continue
   z=b[:];z[i]=0;z[m]=0;z[l]=p;f(z,l,p,s,h+(l,),c+(m,),o);v=1
 if not v and len(h)>1:o.append((h,c))
def G(b,s):
 o=[];w=[]
 for i,p in enumerate(b):
  if p*s>0:
   w.append((i,p));f(b,i,p,s,(i,),(),o)
 if o:return o
 for i,p in w:
  for t,d in S[i]:
   if b[t]==0 and(abs(p)==2 or d==s):o.append(((i,t),()))
 return o
def A(b,m):
 h,c=m;z=b[:];p=z[h[0]];z[h[0]]=0
 for q in c:z[q]=0
 q=h[-1]//4+1
 if abs(p)==1 and q==(8 if p>0 else 1):p*=2
 z[h[-1]]=p;return z
def Q(b,s,a,e,n,q):
 D[0]+=1
 if D[0]>B:raise X
 t=V(b,s)
 if t>=e:return e
 if t>a:a=t
 if q>24 or n>=40:return a
 o=[]
 for i,p in enumerate(b):
  if p*s>0:f(b,i,p,s,(i,),(),o)
 if not o:return a
 o.sort(key=lambda m:-len(m[1]))
 for m in o:
  t=-Q(A(b,m),-s,-e,-a,0,q+1)
  if t>=e:return e
  if t>a:a=t
 return a
def R(b,s,d,a,e,n,p):
 D[0]+=1
 if D[0]>B:raise X
 if n>=40:return 0
 if d<=0:return Q(b,s,a,e,n,0)
 y=(tuple(b),s);g=T.get(y);t=None
 if g:
  z,w,u,t=g
  if u>=d:
   if w==0:return z
   if w==1 and z>=e:return z
   if w==2 and z<=a:return z
 m=G(b,s)
 if not m:return -100000+p
 k=L.get(p,(None,None))
 z=[(100*len(v[1])+(50 if abs(b[v[0][0]])==1 and(v[0][-1]>27 if s>0 else v[0][-1]<4)else 0)+H.get((v[0][0],v[0][-1]),0)+(500 if v==k[0]else 400 if v==k[1]else 0)+(10000 if v==t else 0),v)for v in m];z.sort(reverse=True);m=[v for _,v in z];z=-100001;w=None;v=a;r=1
 for mv in m:
  q=A(b,mv);n2=0 if mv[1] else n+1
  if r:t=-R(q,-s,d-1,-e,-v,n2,p+1);r=0
  else:
   t=-R(q,-s,d-1,-v-1,-v,n2,p+1)
   if v<t<e:t=-R(q,-s,d-1,-e,-v,n2,p+1)
  if t>z:z=t;w=mv
  if t>v:
   v=t
   if v>=e:
    if not mv[1]:
     kk=L.setdefault(p,[None,None])
     if mv!=kk[0]:kk[1]=kk[0];kk[0]=mv
    y=mv[0][0],mv[0][-1];H[y]=H.get(y,0)+d*d
    break
 T[y]=(z,2 if z<=a else 1 if z>=e else 0,d,w)
 return z
def M(b,s,n):
 m=G(b,s)
 if not m:return None
 if len(m)==1:return m[0]
 T.clear();H.clear();L.clear();D[0]=0;w=m[0]
 m.sort(key=lambda v:(-len(v[1]),v))
 d=1
 while d<40:
  try:
   z=v=a=-100001;y=None
   for mv in m:
    q=A(b,mv);n2=0 if mv[1] else n+1
    t=-R(q,-s,d-1,-100000,-a,n2,1)
    if t>z:z=t;y=mv
    if t>a:a=t
   w=y;m.remove(y);m.insert(0,y);d+=1
  except X:break
 return w
def post(h,path,body):
 h.request('POST',path,json.dumps(body),{'Content-Type':'application/json'})
 r=h.getresponse();d=r.read()
 if r.status>=400:raise ValueError(d)
 return json.loads(d)
def main():
 u=U.urlparse(os.getenv('MAKEFUN_ENV_URL'));h=C.HTTPConnection(u.hostname,u.port or 80);q=u.path or ''
 while True:
  g=post(h,q+'/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   p,s,n=g['position'].split();b=[{'b':1,'B':2,'w':-1,'W':-2,'.':0}[c] for c in p]
   sd=1 if s=='b' else -1;nc=int(n)
   mv=M(b,sd,nc);nm=''.join(N(x) for x in mv[0])
   lm=g.get('legal_moves') or []
   if lm and nm not in lm:
    nm=lm[0]
    for v in G(b,sd):
     if ''.join(N(x) for x in v[0])==nm:mv=v;break
   try:g=post(h,q+'/move',{'game':g['game'],'move':nm})
   except ValueError:
    if lm:g=post(h,q+'/move',{'game':g['game'],'move':lm[0]})
    else:return
main()
