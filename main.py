import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
ST=[-1]*128;JU=[-1]*128
for s in range(32):
 r,f=s>>2,(s&3)<<1|(s>>2)&1
 for d,(dr,df)in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8:
   ST[s*4+d]=r1*4+(f1>>1);r2,f2=r1+dr,f1+df
   if 0<=r2<8 and 0<=f2<8:JU[s*4+d]=r2*4+(f2>>1)
DR={1:(0,1),2:(0,1,2,3),3:(2,3),4:(0,1,2,3)}
ADV=(0,4,8,13,19,26,34,44)
def pst(p,s):
 r,f=s>>2,(s&3)<<1|(s>>2)&1
 if p==1:return ADV[r]+(5 if 2<=f<=5 else -2 if f in(0,7)else 0)
 if p==3:return ADV[7-r]+(5 if 2<=f<=5 else -2 if f in(0,7)else 0)
 return (min(r,7-r)+min(f,7-f))*4
VAL=(0,100,310,100,310)
def ev(b):
 t=0
 for s in range(32):
  p=b[s]
  if p:
   v=VAL[p]+pst(p,s)
   t+=v if p<3 else -v
 return t
def jumps(b,s,p,path,cap,out):
 any=False
 for d in DR[p]:
  l=JU[s*4+d]
  if l<0 or b[l]:continue
  m=ST[s*4+d];q=b[m]
  if not q or (q<3)==(p<3):continue
  any=True;b[m]=0;path.append(l);cap.append(m)
  if p==1 and l>=28 or p==3 and l<4:out.append((tuple(path),tuple(cap),1))
  else:jumps(b,l,p,path,cap,out)
  cap.pop();path.pop();b[m]=q
 if not any and cap:out.append((tuple(path),tuple(cap),0))
def gen(b,side):
 out=[];lo=1 if side==0 else 3
 for s in range(32):
  p=b[s]
  if lo<=p<=lo+1:
   b[s]=0;jumps(b,s,p,[s],[],out);b[s]=p
 if out:return out,1
 for s in range(32):
  p=b[s]
  if lo<=p<=lo+1:
   for d in DR[p]:
    t=ST[s*4+d]
    if t>=0 and not b[t]:out.append(((s,t),(),1 if p==1 and t>=28 or p==3 and t<4 else 0))
 return out,0
def mk(b,mv):
 path,cap,cr=mv;f=path[0];t=path[-1];p=b[f];tk=[b[c]for c in cap]
 for c in cap:b[c]=0
 b[f]=0;b[t]=p+1 if cr else p
 return tk
def um(b,mv,tk):
 path,cap,cr=mv;f=path[0];t=path[-1];p=b[t]
 b[t]=0;b[f]=p-1 if cr else p
 for i,c in enumerate(cap):b[c]=tk[i]
N=[0];BUD=3200;TT={}
class TO(Exception):pass
MATE=100000
def qs(b,side,a,be,ply,q,dep):
 if q>=40:return 0
 mv,cap=gen(b,side)
 if not mv:return -MATE+ply
 if not cap or dep<=0:
  v=ev(b);return v if side==0 else -v
 N[0]+=1
 if N[0]>BUD:raise TO
 best=-MATE
 for m in mv:
  tk=mk(b,m);v=-qs(b,1-side,-be,-a,ply+1,0,dep-1);um(b,m,tk)
  if v>best:best=v
  if v>a:a=v
  if a>=be:break
 return best
def sr(b,side,depth,a,be,ply,q):
 if q>=40:return 0
 N[0]+=1
 if N[0]>BUD:raise TO
 if depth<=0:return qs(b,side,a,be,ply,q,12)
 key=(bytes(b),side,q if q>24 else 0)
 hit=TT.get(key)
 tm=None
 if hit and hit[0]>=depth:
  if hit[2]==0:return hit[1]
  if hit[2]==1:a=max(a,hit[1])
  else:be=min(be,hit[1])
  if a>=be:return hit[1]
  tm=hit[3]
 mv,cap=gen(b,side)
 if not mv:return -MATE+ply
 def ordr(m):
  return (0 if m==tm else 1,-sum(VAL[b[c]]for c in m[1]),-len(m[1]))
 mv.sort(key=ordr)
 best=-MATE;bm=mv[0];a0=a
 for m in mv:
  tk=mk(b,m);v=-sr(b,1-side,depth-1,-be,-a,ply+1,0 if cap else q+1);um(b,m,tk)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:break
 TT[key]=(depth,best,0 if a0<best<be else 2 if best<=a0 else 1,bm)
 return best
NM={s:"abcdefgh"[(s&3)<<1|(s>>2)&1]+str((s>>2)+1)for s in range(32)}
def choose(text):
 global BUD
 sq,sd,q=text.split();b=[{".":0,"b":1,"B":2,"w":3,"W":4}[c]for c in sq]
 side=0 if sd=="b"else 1;q=int(q)
 n=sum(1 for x in b if x)
 BUD=3200 if n>12 else 6000 if n>6 else 9500
 mv,cap=gen(b,side)
 if len(mv)==1:return "".join(NM[s]for s in mv[0][0])
 TT.clear();N[0]=0;best=mv[0]
 try:
  for depth in range(1,64):
   a=-MATE;be=MATE;bv=-MATE
   def ordr(m):return (-sum(VAL[b[c]]for c in m[1]),-len(m[1]))
   mv.sort(key=ordr)
   for m in mv:
    tk=mk(b,m);v=-sr(b,1-side,depth-1,-be,-a,1,0 if cap else q+1);um(b,m,tk)
    if v>bv:bv=v;cur=m
    if v>a:a=v
   best=cur
 except TO:pass
 return "".join(NM[s]for s in best[0])
def post(path,body):
 req=urllib.request.Request(U+path,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(req)as res:return json.load(res)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"])})
