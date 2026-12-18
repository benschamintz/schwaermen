import sys;import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from skizzenlib import *
f=.3326;W,H=288,227;S=Sc(W,H,21);X=S.xx;Y=S.yy
P=lambda pts:[(x*f,y*f) for x,y in pts]
S.shade(np.ones((H,W),bool),hx('#b9b99c'),hx('#cbcaad'),.15+Y/80+.2*(S.fbm(X*.03,Y*.3)-.5),hx('#d8d6bb'))
fogC=lambda m,dark,mid,lite,t:S.shade(m,hx(dark),hx(mid),t,hx(lite))
# linke Baumgruppe im Dunst: runde, blaugraue Kronen
for cx,cy,rx,ry in [(25,150,35,75),(90,110,45,60),(150,150,40,70),(210,175,35,55),(255,190,28,45),(120,190,40,40)]:
    d=((X-cx*f)/(rx*f))**2+((Y-cy*f)/(ry*f))**2;m=(d<.75+.6*(S.fbm(X*.45,Y*.45)-.2))&(Y<250*f)
    fogC(m,'#7f8c8c','#939f9c','#a9b2ab',.5-.5*(X-cx*f)/(rx*f)-.25*(Y-cy*f)/(ry*f)+.2*(S.fbm(X*.8,Y*.8)-.5))
    S.line(cx*f,(cy+ry*.5)*f,cx*f,250*f,hx('#5e625c'),1,.7)
# Ufer hinten (Schnee) und rechtes Ufer als Keil
S.shade(S.poly(P([(0,240),(540,248),(866,262),(866,300),(520,292),(0,292)])),hx('#c5c4b5'),hx('#e2e1d7'),.5+.45*S.fbm(X*.25,Y*.4),hx('#efeee7'))
S.shade(S.poly(P([(500,280),(866,262),(866,440),(800,420),(700,370),(600,325),(520,292)])),hx('#c9c8bb'),hx('#e5e3d9'),.5+.45*S.fbm(X*.2,Y*.3),hx('#f1efe8'))
water=S.poly(P([(0,290),(520,290),(600,325),(700,370),(800,420),(866,440),(866,681),(0,681)]))
S.shade(water,hx('#7d8468'),hx('#9ba184'),.75-(Y-96)/120+.15*(S.fbm(X*.02,Y*.9)-.5),hx('#b0b495'))
# Spiegelung der Baumgruppe und der Kronen
for cx,cy,rx,ry in [(90,380,90,70),(200,360,70,50),(380,330,150,45)]:
    d=((X-cx*f)/(rx*f))**2+((Y-cy*f)/(ry*f))**2;S.shade(water&(d<.8+.4*S.fbm(X*.5,Y*.6)),hx('#6c7566'),hx('#7f887a'),.5+.25*np.sin(Y*1.4)+.2*(S.fbm(X,Y)-.5))
# Baumreihe: von rechts vorn tief nach links hinten, Fluchtpunkt (250,245)
r=np.random.default_rng(5);trees=[]
s=1.0
while s>.1:
    trees.append(s);s*=.8+r.random()*.13
for s in sorted(trees):
    x=(250+590*s)*f;base=(245+37*s)*f;h=760*s*f;w=max(1,17*s*f);lean=r.normal(0,.04)
    top=base-h;tc=hx('#4b3a2e') if s>.35 else hx('#6a5f52');cc=hx('#5d6162') if s>.35 else hx('#7a8282')
    # Krone: dunstige, oben abgerundete Haube
    cy0=max(-5,top);cy1=top+h*.45
    for yy in range(int(cy0),int(cy1)):
        u=(yy-top)/(h*.45);ww=(14+30*s)*f*np.sqrt(max(0,np.sin(np.pi*min(1,u*1.15))))
        for xx in range(int(x-ww),int(x+ww)+1):
            if S.fbm(xx*.6,yy*.6)>.33:S.put(xx+lean*(base-yy),yy,cc,.75)
    bend=r.normal(0,3)*s;ph=r.random()*6
    for yy in range(int(max(0,top+h*.25)),int(base)):
        u=(base-yy)/h;ww=w*(1.35-.55*u);off=lean*(base-yy)+bend*np.sin(u*2.4+ph)
        for k in range(max(1,int(round(ww)))):S.put(x-ww/2+k+off,yy,tc,.95)
        if s>.3 and r.random()<.012:  # kurzer Aststummel
            d=r.choice([-1,1]);S.line(x+off,yy,x+off+d*r.uniform(3,7)*s,yy-r.uniform(2,6)*s,tc,1,.85)
    # Spiegelung: Stamm nach unten, gewellt
    for yy in range(int(base+6*s),int(min(H,base+h*.9))):
        u=(yy-base)/h;wob=(S.vn(yy*.18,x*.5)-.5)*(1+u*4)+(S.vn(yy*.9,x)-.5)*.8
        if water[min(H-1,yy),min(W-1,int(x))]:
            for k in range(int(round(w))):S.put(x-w/2+k+wob,yy,tc,.55*(1-u*.4))
# Schnee auf dem fernen Ufer vor den Stammfüßen
S.shade(S.poly(P([(250,246),(866,268),(866,284),(250,252)]))&(S.fbm(X*.7,Y*.8)>.42),hx('#dddcd1'),hx('#efeee6'),.6)
# linkes Vorderufer: Schneeböschung mit braunem Schilfsaum zum Wasser
bank=S.poly(P([(0,435),(60,450),(130,500),(200,570),(260,640),(300,681),(0,681)]))
S.shade(bank,hx('#c9c6ba'),hx('#e4e2d8'),.5+.45*S.fbm(X*.18,Y*.25)+.15*(X/60),hx('#f2f0ea'))
for _ in range(140):
    t=r.random();x=(t*300)*f;y=(435+t*246)*f+r.normal(-1,1.5);S.line(x,y,x+r.normal(.5,.6),y-r.uniform(2,7),hx('#6a5233'),1,.8)
for _ in range(40):
    x=r.uniform(0,120)*f;y=r.uniform(440,520)*f;S.line(x,y,x+r.normal(.3,.5),y-r.uniform(3,8),hx('#7a6040'),1,.8)
S.swarm(140,38,1100,52,14,.1,hx('#3e3c33'),7)
S.paar(30,214,15,hx('#29292b'),hx('#353844'))
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','docs','levels','entwuerfe')
im=S.img(3);im.save(os.path.join(OUT,'skizze-baumreihe-spiegelwasser.png'));side_by_side(REF+'pappel-spiegelung.jpg',im,os.path.join(OUT,'skizze-baumreihe-spiegelwasser-vergleich.png'))
