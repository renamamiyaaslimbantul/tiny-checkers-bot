import http.client as hc,json,os,sys,urllib.parse as up
U=up.urlparse(os.environ["MAKEFUN_ENV_URL"]);C=hc.HTTPConnection(U.hostname,U.port or 80,timeout=15)
def P(p,b):C.request("POST",p,json.dumps(b),{"content-type":"application/json"});r=C.getresponse();d=r.read();return json.loads(d)if r.status<400 else sys.exit(r.status)
SQ=[];NB=[]
for i in range(32):r,f=i>>2,(i&3)*2+((i>>2)&1);SQ.append("abcdefgh"[f]+str(r+1));NB.append([((r+dr<<2)+(f+df>>1)if 0<=r+dr<8 and 0<=f+df<8 else-1,(r+2*dr<<2)+(f+2*df>>1)if 0<=r+2*dr<8 and 0<=f+2*df<8 else-1)for dr,df in((1,-1),(1,1),(-1,-1),(-1,1))])
def pc(x):return x.bit_count()
def gc(bm,bk,wm,wk,t):
 oc=bm|bk|wm|wk;en=bm|bk if t else wm|wk;my=wm|wk if t else bm|bk;kg=wk if t else bk;out=[];ds0=(2,3)if t else(0,1)
 def df(sq,ik,cp,pt,cr):
  fd=0
  for d in((0,1,2,3)if ik else ds0):
   s1,s2=NB[sq][d]
   if s2>=0 and(en>>s1)&1 and ((cp>>s1)&1)^1 and not(oc>>s2)&1:
    fd=1;nc=cp|1<<s1;ncr=cr or(not ik and(s2<4 if t else s2>=28))
    if ncr and not ik:out.append((pt[0],s2,nc,1,pt+(s2,)))
    else:df(s2,ik,nc,pt+(s2,),cr)
  if not fd and cp:out.append((pt[0],sq,cp,cr,pt))
 m=my
 while m:b=m&-m;sq=b.bit_length()-1;m^=b;oc^=b;df(sq,(kg>>sq)&1,0,(sq,),0);oc|=b
 return out
def gs(bm,bk,wm,wk,t):
 oc=bm|bk|wm|wk;my=wm|wk if t else bm|bk;kg=wk if t else bk;out=[];m=my;ds0=(2,3)if t else(0,1)
 while m:
  b=m&-m;sq=b.bit_length()-1;m^=b;ik=(kg>>sq)&1
  for d in((0,1,2,3)if ik else ds0):
   s1,_=NB[sq][d]
   if s1>=0 and not(oc>>s1)&1:out.append((sq,s1,0,not ik and(s1<4 if t else s1>=28),(sq,s1)))
 return out
def ev(bm,bk,wm,wk,t):
 n0,n1,n2,n3=pc(bm),pc(bk),pc(wm),pc(wk);tot=n0+n1+n2+n3;kv=145 if tot>10 else 160;mat=(n0-n2)*100+(n1-n3)*kv
 sc=mat+(pc(bm&0xfff000)-pc(wm&0xfff00)+pc(bm&0xff00000)-pc(wm&0xff0))*6+(pc((bm|bk)&0x666600)-pc((wm|wk)&0x666600))*7-(pc((bm|bk)&0x18181818)-pc((wm|wk)&0x18181818))*5
 if n2+n3>2:sc+=pc(bm&0xf)*6
 if n0+n1>2:sc-=pc(wm&0xf0000000)*6
 if tot<=10:sc+=(pc(bk&0x6666000)-pc(wk&0x6666000))*10
 if mat>50:sc+=(24-tot)*3
 elif mat<-50:sc-=(24-tot)*3
 return(-sc if t else sc)+6
TT={}
def pm(bm,bk,wm,wk,t,mv):
 fr,to,cp,cr,_=mv;f=1<<fr;o=1<<to
 if t:
  if wm&f:wm^=f;wk|=o*cr;wm|=o*(1-cr)
  else:wk^=f|o
  bm&=~cp;bk&=~cp
 else:
  if bm&f:bm^=f;bk|=o*cr;bm|=o*(1-cr)
  else:bk^=f|o
  wm&=~cp;wk&=~cp
 return bm,bk,wm,wk
def ch(pos,lg,pl0):
 if len(lg)<2:return lg[0]
 ps=pos.split();t=1 if ps[1]=="w"else 0;nc0=int(ps[2]);bm=bk=wm=wk=0
 for i,c in enumerate(ps[0]):
  if c=="b":bm|=1<<i
  elif c=="B":bk|=1<<i
  elif c=="w":wm|=1<<i
  elif c=="W":wk|=1<<i
 if len(TT)>1e5:TT.clear()
 nd=0;bg=16000;ab=0
 def abf(bm,bk,wm,wk,t,d,al,be,nc,pl,py):
  nonlocal nd,ab;nd+=1
  if nd>=bg and py>0:ab=1;return 0
  if nc>39 or pl>399:return 0
  k=(bm,bk,wm,wk,t);en=TT.get(k);tm=None
  if d and en:
   ed,ef,es,tm=en
   if ed>=d and(ef==0 or(ef==1 and es>=be)or(ef==2 and es<=al)):return es
  ms=gc(bm,bk,wm,wk,t);ic=1
  if not ms:
   if d<=0:return-29000 if not gs(bm,bk,wm,wk,t)else ev(bm,bk,wm,wk,t)
   ms=gs(bm,bk,wm,wk,t);ic=0
  if not ms:return-29000+py
  ms.sort(key=lambda m:(m==tm,pc(m[2]),m[3]),reverse=1);bs=-99999;bmv=ms[0];oa=al
  for mv in ms:
   a,b,c,e=pm(bm,bk,wm,wk,t,mv);sc=-abf(a,b,c,e,t^1,d-1 if d else 0,-be,-al,(1-ic)*(nc+1),pl+1,py+1)
   if ab:return 0
   if sc>bs:bs=sc;bmv=mv
   if sc>al:
    al=sc
    if al>=be:break
  if d:TT[k]=(d,0 if oa<bs<be else(1 if bs>=be else 2),bs,bmv)
  return bs
 ls=set(lg);bs0=lg[0]
 for d in range(1,16):
  ab=nd=0;ms=gc(bm,bk,wm,wk,t);ic=1
  if not ms:ms=gs(bm,bk,wm,wk,t);ic=0
  if not ms:break
  en=TT.get((bm,bk,wm,wk,t));tm=en[3]if en else None;ms.sort(key=lambda m:(m==tm,pc(m[2]),m[3]),reverse=1);al=-99999;be=99999;cb=0
  for mv in ms:
   a,b,c,e=pm(bm,bk,wm,wk,t,mv);sc=-abf(a,b,c,e,t^1,d-1,-be,-al,(1-ic)*(nc0+1),pl0+1,1)
   if ab:break
   if sc>al:al=sc;cb=mv
  if cb and not ab:
   s="".join(SQ[x]for x in cb[4])
   if s in ls:bs0=s
  if nd*2>=bg or ab:break
 return bs0
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=P("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"],g["plies"])})
