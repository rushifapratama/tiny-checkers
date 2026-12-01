import json,os,sys,urllib.request as q,urllib.error as w
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
R=[i//4 for i in range(32)];F=[(i%4)*2+i//4%2 for i in range(32)]
N=["abcdefgh"[F[i]]+str(R[i]+1) for i in range(32)]
I={s:i for i,s in enumerate(N)}
B=[]
for i in range(32):
 r,f=R[i],F[i];d=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b;s=x*4+y//2 if 0<=x<8 and 0<=y<8 else -1
  x2,y2=r+2*a,f+2*b;t=x2*4+y2//2 if 0<=x2<8 and 0<=y2<8 else -1
  d.append((s,t))
 B.append(d)
P=[R[i]*6+(5 if F[i] in(3,4) else 0)+(6 if R[i]==0 else 0) for i in range(32)]
K=[6-abs(F[i]-3)-abs(R[i]-3) for i in range(32)]
Z=[0]*32
W=[Z,[100+P[i] for i in range(32)],[175+K[i] for i in range(32)],[-175-K[31-i] for i in range(32)],[-100-P[31-i] for i in range(32)]]
T={};H={};NN=0;LM=25000
class A(Exception):pass
def ev(b):
 t=0;n=0
 for i,p in enumerate(b):
  t+=W[p][i];n+=p!=0
 return t+t*(24-n)//32 if n<24 else t
def jp(b,i,p,s,h):
 r=[];d=range(4) if p*p==4 else (0,1) if s>0 else (2,3)
 for x in d:
  a,c=B[i][x]
  if c<0 or b[c] or b[a]*s>=0:continue
  v=b[a];b[a]=0;b[i]=0;b[c]=p
  if p*p==1 and(c>27 if s>0 else c<4):r.append(h+(c,))
  else:
   z=jp(b,c,p,s,h+(c,));r+=z if z else[h+(c,)]
  b[a]=v;b[i]=p;b[c]=0
 return r
def gn(b,s):
 c=[];o=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  c+=jp(b,i,p,s,(i,))
  if not c:
   d=range(4) if p*p==4 else(0,1)if s>0 else(2,3)
   for x in d:
    t=B[i][x][0]
    if t>=0 and not b[t]:o.append((i,t))
 return c or o
def ap(b,m,s):
 o=b[m[0]];b[m[0]]=0;c=[];p=o
 for a,d in zip(m,m[1:]):
  if abs(R[d]-R[a])==2:
   z=(R[a]+R[d])//2*4+((F[a]+F[d])//2)//2;c.append((z,b[z]));b[z]=0
 q=m[-1]
 if p*p==1 and(q>27 if s>0 else q<4):p=o*2
 b[q]=p;return c,o
def un(b,m,c,o):
 b[m[-1]]=0;b[m[0]]=o
 for z,v in c:b[z]=v
def sc(b,s,d,a,bb,pl,q):
 global NN;NN+=1
 if NN>LM:raise A
 if q>=40:return 0
 k=(tuple(b),s,q if q+d>=40 else 0);t=T.get(k)
 if t and t[0]>=d and abs(t[1])<90000:
  v=t[1]
  if t[2]==0:return v
  if t[2]==1 and v>=bb:return v
  if t[2]==2 and v<=a:return v
 ms=gn(b,s)
 if not ms:return -99999+pl
 a0=a
 if d<=0:
  if abs(R[ms[0][1]]-R[ms[0][0]])<2:return s*ev(b)
  v=s*ev(b)
  if v>=bb:return bb
  if v>a:a=v
 tm=t[3] if t else None
 ms.sort(key=lambda m:(0 if m==tm else 1,-len(m),-H.get((m[0],m[1]),0)))
 bv=-10**9;bm=ms[0]
 for m in ms:
  c,o=ap(b,m,s)
  try:v=-sc(b,-s,d-1,-bb,-a,pl+1,0 if c else q+1)
  except A:un(b,m,c,o);raise
  un(b,m,c,o)
  if v>bv:bv=v;bm=m
  if bv>a:a=bv
  if a>=bb:
   H[(m[0],m[1])]=H.get((m[0],m[1]),0)+d*d;break
 T[k]=(d,bv,1 if bv>=bb else 2 if bv<=a0 else 0,bm);return bv
def ch(g):
 global NN
 p=g["position"].split();b=[0]*32
 for i,c in enumerate(p[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(c,0)
 s=1 if p[1]=="b" else-1;lg=g["legal_moves"]
 if len(lg)<2:return lg[0]
 ms=[tuple(I[x[i:i+2]] for i in range(0,len(x),2)) for x in lg]
 best=ms[0];NN=0
 if len(T)>300000:T.clear()
 for d in range(1,12):
  try:
   if best in ms:ms.remove(best);ms.insert(0,best)
   bv=-10**9;nb=best
   for m in ms:
    c,o=ap(b,m,s)
    try:v=-sc(b,-s,d-1,-10**9,10**9,1,0 if c else int(p[2])+1)
    except A:un(b,m,c,o);raise
    un(b,m,c,o)
    if v>bv:bv=v;nb=m
   best=nb
  except A:break
 return "".join(N[x] for x in best)
def post(p,body):
 r=q.Request(E+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with q.urlopen(r) as x:return json.load(x)
 except w.HTTPError as e:sys.exit(p+": HTTP "+str(e.code))
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  g=post("/move",{"game":g["game"],"move":ch(g)})
 print("game",g.get("game"),g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
