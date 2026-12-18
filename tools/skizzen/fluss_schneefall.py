import sys;import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from skizzenlib import *
f=288/736;W,H=288,213;S=Sc(W,H,31);X=S.xx;Y=S.yy
P=lambda pts:[(x*f,y*f) for x,y in pts]
A=lambda *v:np.array(v)*f
S.shade(np.ones((H,W),bool),hx('#bdb6b6'),hx('#cdc6c4'),.25+Y/50+.2*(S.fbm(X*.03,Y*.2)-.5),hx('#d8d2cf'))
# dunkler Bergrücken rechts
S.shade(S.poly(P([(460,105),(560,80),(640,55),(736,42),(736,150),(460,150)])),hx('#4c5466'),hx('#5d6577'),.4+.3*S.fbm(X*.1,Y*.2)-.3*(X-180)/100)
# ferne blaugraue Hügel links
S.shade(S.under(A(0,100,250,350,480),A(118,126,120,114,110),A(176,176,176,176,176)),hx('#78808f'),hx('#8b93a0'),.45+.3*S.fbm(X*.08,Y*.3)-.3*(Y-45)/20)
S.shade(S.poly(P([(480,108),(736,140),(736,150),(480,150)])),hx('#78808f'),hx('#8b93a0'),.4)
# dunkler Nadelwald in der Mitte: Spitzen
r=np.random.default_rng(6)
for x in np.arange(250,500,5.5):
    top=(150-r.uniform(25,62)*(1 if 280<x<430 else .6))*f;bx=x*f;w=r.uniform(1.6,2.8)
    for yy in range(int(top),int(150*f)):
        u=(yy-top)/(150*f-top);ww=w*u
        for xx in range(int(bx-ww),int(bx+ww)+1):S.put(xx,yy,hx('#3c4352') if (xx+yy)%5 else hx('#4a5262'),.95)
# ferner Flussarm hinten (dunkel), Schneefelder
S.shade(S.poly(P([(0,150),(480,150),(500,175),(220,182),(0,180)])),hx('#6a6c74'),hx('#7d7f86'),.4+.3*S.fbm(X*.1,Y*.6))
snow=lambda m,t:S.shade(m,hx('#c9c4c7'),hx('#e0dcdb'),t,hx('#efecea'))
snow(S.poly(P([(0,175),(220,172),(300,185),(240,205),(180,205),(150,250),(0,295)])),.6+.35*S.fbm(X*.15,Y*.3))
# rechter Hang: Schnee steigt nach rechts, mit rosa Altgras
slope=S.poly(P([(480,150),(600,135),(736,150),(736,545),(380,545),(470,470),(560,420),(590,350),(520,280),(470,240),(500,180)]))
n=S.fbm(X*.12,Y*.12)
snow(slope,.55+.35*n-.2*(S.fbm(X*.3,Y*.8)-.5))
grass=slope&(S.fbm(X*.05+4,Y*.45)>.6)&(Y>170*f)&(Y<430*f)
S.shade(grass,hx('#b8908a'),hx('#cfa79c'),.4+.4*S.fbm(X*.5,Y*.5),hx('#dcbab0'))
# Fluss: graugrüne Wasserfläche, nach vorn breiter
water=S.poly(P([(220,182),(500,178),(470,240),(520,280),(590,350),(560,420),(470,470),(380,545),(0,545),(0,440),(80,410),(250,370),(350,300),(180,300),(0,330),(0,300),(150,262),(180,210),(240,205)]))
S.shade(water,hx('#6d6c66'),hx('#7d7c75'),.55-(Y-70)/220+.2*(S.fbm(X*.02,Y*.9)-.5),hx('#8d8c85'))
# Eisschollen links: flache weiße Platten mit dunkler Kante
for poly in [[(0,295),(150,262),(180,245),(175,270),(60,290),(0,302)],[(0,345),(180,300),(350,298),(250,370),(80,410),(0,440)],[(250,205),(420,205),(470,218),(380,222),(260,215)]]:
    m=S.poly(P(poly));snow(m,.6+.3*S.fbm(X*.2,Y*.3))
    edge=m&~np.roll(m,-1,0)
    for (yy,xx) in zip(*np.where(edge)):S.put(xx,yy+1,hx('#4a4a48'),.8)
# Nadelbäume am rechten Hang (spitze, dunkle Kegel)
def conifer(x,base,h,w):
    x*=f;base*=f;h*=f;w*=f
    for yy in range(int(base-h),int(base)):
        u=(yy-base+h)/h;tier=((yy*1.0/max(2.5,h*.09))%1);ww=w*np.sqrt(max(u,0))*(.62+.45*tier)+(S.vn(yy*.9,x)-.5)*1.2
        for xx in range(int(x-ww+(S.vn(yy*.7,x+3)-.5)),int(x+ww)+1):
            l=(xx-x)/max(ww,1)+.3*(S.fbm(xx*.7,yy*.4)-.5)
            S.put(xx,yy,hx('#3f463f') if l<-.1 else hx('#4f574d') if l<.5 else hx('#626a5f'),.95)
for x,b,h,w in [(560,200,22,6),(620,215,25,6),(720,240,30,7),(640,420,140,26),(600,470,95,20),(515,545,140,24),(705,440,80,16),(735,420,120,18)]:conifer(x,b,h,w)
# kahle Stämmchen links am Ufer
for x,b,h in [(68,245,55),(125,248,50),(30,230,30),(85,240,35)]:
    for k in range(7):
        dx=r.normal(0,2.2);S.line(x*f+r.normal(0,.8),b*f,x*f+dx,(b-h*r.uniform(.55,1))*f,hx('#5a4f55') if k%2 else hx('#7a6670'),1,.8)
# rosa Gras vorn unten
for _ in range(220):
    x=r.uniform(290,520)*f;y=r.uniform(470,545)*f;S.line(x,y,x+r.normal(0,.8),y-r.uniform(3,9),hx('#b88a80'),1,.7)
S.swarm(150,36,1000,48,12,.04,hx('#3c3a40'),8)
S.snow(380,hx('#ffffff'),5)
S.paar(232,206,14,hx('#2a2a2e'),hx('#373a46'))
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','docs','levels','entwuerfe')
im=S.img(3);im.save(os.path.join(OUT,'skizze-fluss-schneefall.png'));side_by_side(REF+'schneefall-fluss.jpg',im,os.path.join(OUT,'skizze-fluss-schneefall-vergleich.png'))
