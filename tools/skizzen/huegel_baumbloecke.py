import sys;import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from skizzenlib import *
f=.334;S=Sc(288,192,4);X=S.xx;Y=S.yy
P=lambda pts:[(x*f,y*f) for x,y in pts]
A=lambda *v:np.array(v)*f
S.shade(np.ones((192,288),bool),hx('#f7f6f1'),hx('#edf0eb'),Y/45)
# drei Hügelzüge hintereinander; der Kamm fängt Licht, darunter wird es dunkler (wie gemalte Hügel)
def hill(xs,ys,c0,c1,c2,seed,fall=26):
    ridge=np.interp(X[0],xs,ys);m=Y>=ridge[None,:];d=Y-ridge[None,:]
    S.shade(m,c0,c1,.95-d/fall+.25*(S.fbm(X*.04+seed,Y*.1)-.5),c2)
hill(A(0,100,230,330,450,600,862),A(122,96,104,90,98,108,104),hx('#a9bfb7'),hx('#b8cbc3'),hx('#c9d8d1'),1)
hill(A(0,120,300,420,560,700,862),A(150,140,112,118,128,140,150),hx('#9fb6ad'),hx('#b0c4bb'),hx('#c4d4cc'),3,22)
hill(A(380,470,560,700,862),A(220,188,160,165,175),hx('#97afa6'),hx('#a9bdb4'),hx('#bccdc5'),7,30)
# heller Wiesenschwung rechts
S.shade(S.poly(P([(560,500),(560,330),(650,280),(760,240),(862,222),(862,500)])),hx('#a6bd8f'),hx('#bccf9f'),.45+.5*(X-187)/100-.2*S.fbm(X*.04,Y*.08),hx('#cadaa9'))
def clumps(mask,seed,rx,ry,dark,mid,lite,hl=.0):
    """Masse aus vielen runden Laubballen, Reihe für Reihe von oben nach unten; Licht von links oben."""
    r=np.random.default_rng(seed);ys,xs=np.where(mask)
    if not len(ys):return
    y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max();row=0
    S.shade(mask,dark,dark,0)
    for cy in np.arange(y0+ry*.6,y1+ry,ry*1.15):
        off=(row%2)*rx;row+=1
        for cx in np.arange(x0-rx+off,x1+rx,rx*1.9):
            cx2=cx+r.normal(0,rx*.3);cy2=cy+r.normal(0,ry*.25);rr=rx*(.8+.4*r.random());ryy=ry*(.9+.5*r.random())
            dx=(X-cx2-(Y-cy2)*.25)/rr;d=dx**2+((Y-cy2)/ryy)**2;m=(d<1+.35*(S.fbm(X*.8,Y*.8)-.5))&mask
            if not m.any():continue
            t=.42-.5*(X-cx2)/rr-.45*(Y-cy2)/ryy-.45*d+hl+.18*(S.fbm(X*.9,Y*.9)-.5)-.18*(Y-y0)/(y1-y0+1)
            S.shade(m,dark,mid,t,lite)
def blockmask(x0,x1,top,bot,seed,rnd=7):
    """Baumblock: Oberkante aus runden, verschieden hohen Lappen, Seiten leicht gewellt, unten ausgefranst."""
    r=np.random.default_rng(seed);x0,x1,top,bot=x0*f,x1*f,top*f,bot*f
    xs=X[0];edge=np.full(xs.shape,1e9);cx=x0
    while cx<x1:
        w=r.uniform(4.5,8);h=top+r.uniform(-1.5,3.5)+(2.5 if cx<x0+5 or cx>x1-6 else 0)
        u=(xs-cx)/w;arc=h+w*.45*(1-np.sqrt(np.clip(1-(2*u-1)**2,0,1)))
        edge=np.where((u>=0)&(u<1),np.minimum(edge,arc),edge);cx+=w*.8
    side=S.wob(Y*0+x0,Y,2.0);side2=S.wob(Y*0+x1,Y+40,2.0)
    m=(X>=x0+side)&(X<=x1+side2)&(Y>=edge[None,:])&(Y<=bot+S.wob(X,X*0+bot,1.2))
    return m
# hintere Blöcke, im Dunst etwas heller und blauer
clumps(blockmask(0,225,195,500,1),1,3.2,5.2,hx('#3a4645'),hx('#4c5957'),hx('#62706c'))
clumps(blockmask(248,550,185,500,2),2,3.2,5.2,hx('#3a4645'),hx('#4c5957'),hx('#62706c'))
# Hecke hinter der Scheune, Scheune
S.shade(S.poly(P([(565,432),(862,428),(862,462),(565,465)])),hx('#7d8f80'),hx('#90a291'),.4+.5*S.fbm(X*.6,Y*.3))
for x in np.arange(565*f,288,2.2):S.line(x,430*f,x,462*f,hx('#6d7f72'),.5,.5)
bx,by=560*f,496*f
S.shade(S.poly([(bx,by-7),(bx+8,by-13),(bx+44,by-13),(bx+52,by-7)]),hx('#c3cbcc'),hx('#e8ecea'),(X-bx)/38)
S.line(bx+8,by-10,bx+46,by-10,hx('#9aa3a4'),1,.8)
S.shade(S.poly([(bx+1,by-7),(bx+51,by-7),(bx+51,by),(bx+1,by)]),hx('#646a68'),hx('#7c827e'),.3+.25*(X-bx)/50)
# Feld links
S.shade(S.poly(P([(0,420),(130,420),(130,500),(0,500)])),hx('#b9ca8e'),hx('#cbd99e'),.5+.3*S.fbm(X*.2,Y*.4))
S.shade(S.poly(P([(130,470),(862,466),(862,500),(130,500)])),hx('#a2b48c'),hx('#b3c39a'),.5)
# vordere Bäume: hoher Block rechts, hoher Baum, runder Busch, kleine Säule, kleiner Busch
clumps(blockmask(415,565,248,500,3,9),3,3,5,hx('#26302b'),hx('#36423b'),hx('#4c5a50'),-.05)
def ell(cx,cy,rx,ry):cx,cy,rx,ry=cx*f,cy*f,rx*f,ry*f;return ((X-cx)/rx)**2+((Y-cy)/ry)**2<1
clumps(ell(240,400,62,102)|blockmask(182,298,330,498,4,12),4,3,5,hx('#26302b'),hx('#36423b'),hx('#4c5a50'),-.05)
clumps(ell(160,456,56,46),5,2.8,3.6,hx('#2a3a33'),hx('#3c4f45'),hx('#55695b'))
clumps(ell(382,440,17,58),6,2.2,4,hx('#26302b'),hx('#36423b'),hx('#4c5a50'))
clumps(ell(347,490,17,13),7,2.2,2.4,hx('#2a3a33'),hx('#3c4f45'),hx('#55695b'))
# Stämme unter den Kronen
for x in [228,246,262,280,375,384]:S.line(x*f,494*f,x*f,500*f,hx('#2f312d'),1)
# Feldweg mit Zaun, gelbgrüner Streifen, blasser Vordergrund
S.shade((Y>=500*f)&(Y<519*f),hx('#8a7f6c'),hx('#9c917c'),.45+.3*S.fbm(X*.15,Y*.8))
for x in np.arange(3,288,10):S.line(x,519*f-3,x,519*f,hx('#4f4a40'))
S.line(0,519*f-2,288,519*f-2,hx('#5f594c'),.6,.6)
S.shade((Y>=519*f)&(Y<546*f),hx('#bfcf7f'),hx('#d4de94'),.35+.4*S.fbm(X*.06,Y*.5)+.2*(Y-173)/9)
S.shade(Y>=546*f,hx('#aebba6'),hx('#c3cdbc'),.5+.3*S.fbm(X*.05,Y*.4))
for cx,cy,rx,ry in [(600,215,40,9),(660,195,22,6),(30,160,26,5),(90,150,22,5),(600,135,18,4),(740,128,14,4),(780,150,12,4),(660,290,22,8),(740,320,40,10),(810,260,30,12),(800,300,35,10)]:
    m=(((X-cx*f)/(rx*f))**2+((Y-cy*f)/(ry*f))**2<.8+.6*(S.fbm(X*.6+cx,Y*.9)-.3));clumps(m,int(cx),2.4,2.2,hx('#6f8279'),hx('#80938a'),hx('#94a69c'))
S.swarm(190,48,1400,58,15,-.12,hx('#2f3633'),5)
S.paar(40,545*f-1,13,hx('#262a2b'),hx('#353a44'))
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','docs','levels','entwuerfe')
im=S.img(3);im.save(os.path.join(OUT,'skizze-huegel-baumbloecke.png'));side_by_side(REF+'hügel-baumblöcke.jpg',im,os.path.join(OUT,'skizze-huegel-baumbloecke-vergleich.png'))
