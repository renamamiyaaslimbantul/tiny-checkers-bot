import http.client as hc,json,os,sys,urllib.parse as up
U=up.urlparse(os.environ["MAKEFUN_ENV_URL"]);C=hc.HTTPConnection(U.hostname,U.port or 80,timeout=15)
def P(p,b):
 C.request("POST",p,json.dumps(b),{"content-type":"application/json"});r=C.getresponse();d=r.read()
 if r.status>=400:sys.exit(f"{p}:{r.status}")
 return json.loads(d)
SQ=[];NB=[]
for i in range(32):
 r,f=i>>2,(i&3)*2+((i>>2)&1);SQ.append("abcdefgh"[f]+str(r+1));d=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r1,f1,r2,f2=r+dr,f+df,r+2*dr,f+2*df
  d.append(((r1<<2)+(f1>>1)if 0<=r1<8 and 0<=f1<8 else -1,(r2<<2)+(f2>>1)if 0<=r2<8 and 0<=f2<8 else -1))
 NB.append(d)
BD=(0,1);WD=(2,3);KD=(0,1,2,3)
def pc(x):return x.bit_count()
def gc(bm,bk,wm,wk,t):
 oc=bm|bk|wm|wk;en=bm|bk if t else wm|wk;my=wm|wk if t else bm|bk;kg=wk if t else bk;out=[]
 def df(sq,ik,cp,pt,cr):
  ds=KD if ik else(WD if t else BD);fd=0
  for d in ds:
   s1,s2=NB[sq][d]
   if s2>=0 and(en>>s1)&1 and not(cp>>s1)&1 and not(oc>>s2)&1:
    fd=1;nc=cp|1<<s1;ncr=cr or(not ik and(s2<4 if t else s2>=28))
    if ncr and not ik:out.append((pt[0],s2,nc,1,pt+(s2,)))
    else:df(s2,ik,nc,pt+(s2,),cr)
  if not fd and cp:out.append((pt[0],sq,cp,cr,pt))
 m=my
 while m:b=m&-m;sq=b.bit_length()-1;m^=b;oc^=b;df(sq,(kg>>sq)&1,0,(sq,),0);oc|=b
 return out
def gs(bm,bk,wm,wk,t):
 oc=bm|bk|wm|wk;my=wm|wk if t else bm|bk;kg=wk if t else bk;out=[];m=my
 while m:
  b=m&-m;sq=b.bit_length()-1;m^=b;ik=(kg>>sq)&1
  for d in(KD if ik else(WD if t else BD)):
   s1,_=NB[sq][d]
   if s1>=0 and not(oc>>s1)&1:out.append((sq,s1,0,not ik and(s1<4 if t else s1>=28),(sq,s1)))
 return out
def ev(bm,bk,wm,wk,t):
 n0,n1,n2,n3=pc(bm),pc(bk),pc(wm),pc(wk);tot=n0+n1+n2+n3;kv=145 if tot>10 else 160
 sc=(n0-n2)*100+(n1-n3)*kv+(pc(bm&0x00fff000)-pc(wm&0x000fff00))*6+(pc(bm&0x0ff00000)-pc(wm&0x00000ff0))*6
 sc+=(pc((bm|bk)&0x00666600)-pc((wm|wk)&0x00666600))*7-(pc((bm|bk)&0x18181818)-pc((wm|wk)&0x18181818))*5
 if n2+n3>2:sc+=pc(bm&0xf)*6
 if n0+n1>2:sc-=pc(wm&0xf0000000)*6
 if tot<=10:sc+=(pc(bk&0x06666000)-pc(wk&0x06666000))*10
 mat=(n0-n2)*100+(n1-n3)*kv
 if mat>50:sc+=(24-tot)*3
 elif mat<-50:sc-=(24-tot)*3
 return(-sc if t else sc)+6
TT={};KL={}
def pm(bm,bk,wm,wk,t,mv):
 fr,to,cp,cr,_=mv;mf=(1<<fr)|(1<<to)
 if t:
  if(wm>>fr)&1:wm^=1<<fr;wk|=(1<<to)if cr else 0;wm|=0 if cr else 1<<to
  else:wk^=mf
  bm&=~cp;bk&=~cp
 else:
  if(bm>>fr)&1:bm^=1<<fr;bk|=(1<<to)if cr else 0;bm|=0 if cr else 1<<to
  else:bk^=mf
  wm&=~cp;wk&=~cp
 return bm,bk,wm,wk
def ch(pos,lg,pl0):
 if len(lg)==1:return lg[0]
 ps=pos.split();t=1 if ps[1]=="w"else 0;nc0=int(ps[2]);bm=bk=wm=wk=0
 for i,c in enumerate(ps[0]):
  if c=="b":bm|=1<<i
  elif c=="B":bk|=1<<i
  elif c=="w":wm|=1<<i
  elif c=="W":wk|=1<<i
 if len(TT)>150000:TT.clear()
 nd=0;bg=16000;ab=0
 def qs(bm,bk,wm,wk,t,al,be,nc,pl):
  nonlocal nd;nd+=1
  if nc>=40 or pl>=400:return 0
  cs=gc(bm,bk,wm,wk,t)
  if not cs:return -29000 if not gs(bm,bk,wm,wk,t)else ev(bm,bk,wm,wk,t)
  cs.sort(key=lambda m:(pc(m[2]),m[3]),reverse=True)
  for mv in cs:
   a,b,c,d=pm(bm,bk,wm,wk,t,mv);sc=-qs(a,b,c,d,t^1,-be,-al,0,pl+1)
   if sc>al:
    al=sc
    if al>=be:return be
  return al
 def abf(bm,bk,wm,wk,t,d,al,be,nc,pl,py):
  nonlocal nd,ab;nd+=1
  if nd>=bg and py>0:ab=1;return 0
  if nc>=40 or pl>=400:return 0
  if d<=0:return qs(bm,bk,wm,wk,t,al,be,nc,pl)
  k=(bm,bk,wm,wk,t);en=TT.get(k);tm=None
  if en is not None:
   ed,ef,es,tm=en
   if ed>=d and(ef==0 or(ef==1 and es>=be)or(ef==2 and es<=al)):return es
  ms=gc(bm,bk,wm,wk,t);ic=1
  if not ms:ms=gs(bm,bk,wm,wk,t);ic=0
  if not ms:return -29000+py
  kl=KL.get(py);ms.sort(key=lambda m:(m==tm,pc(m[2]),m[3],m==kl),reverse=True)
  bs=-99999;bmv=ms[0];oa=al
  for mv in ms:
   a,b,c,e=pm(bm,bk,wm,wk,t,mv);sc=-abf(a,b,c,e,t^1,d-1,-be,-al,0 if ic else nc+1,pl+1,py+1)
   if ab:return 0
   if sc>bs:bs=sc;bmv=mv
   if sc>al:
    al=sc
    if al>=be:
     if not ic:KL[py]=mv
     break
  TT[k]=(d,0 if oa<bs<be else(1 if bs>=be else 2),bs,bmv);return bs
 ls=set(lg);bs0=lg[0]
 for d in range(1,16):
  ab=nd=0;ms=gc(bm,bk,wm,wk,t);ic=1
  if not ms:ms=gs(bm,bk,wm,wk,t);ic=0
  if not ms:break
  en=TT.get((bm,bk,wm,wk,t));tm=en[3]if en else None
  ms.sort(key=lambda m:(m==tm,pc(m[2]),m[3]),reverse=True)
  al=-99999;be=99999;cb=None
  for mv in ms:
   a,b,c,e=pm(bm,bk,wm,wk,t,mv);sc=-abf(a,b,c,e,t^1,d-1,-be,-al,0 if ic else nc0+1,pl0+1,1)
   if ab:break
   if sc>al:al=sc;cb=mv
  if not ab and cb is not None:
   s="".join(SQ[x]for x in cb[4])
   if s in ls:bs0=s
   if al>20000:break
  if nd*2>=bg or ab:break
 return bs0
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=P("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"],g["plies"])})
 print(f"game {g['game']}: {g['outcome']} ({g['opponent']})",file=sys.stderr)
