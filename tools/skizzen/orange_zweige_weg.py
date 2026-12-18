import sys;import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from skizzenlib import *
f=.334;S=Sc(288,191,11);X=S.xx;Y=S.yy
P=lambda pts:[(x*f,y*f) for x,y in pts]
A=lambda *v:np.array(v)*f
S.shade(np.ones((191,288),bool),hx('#a8939a'),hx('#bba3a6'),.2+Y/80+.25*(S.fbm(X*.02,Y*.4)-.5),hx('#cdb2ae'))
# Hügelband am Horizont (rotbraunes Heideland), darunter ferne Felder
S.shade(S.under(A(420,520,650,862),A(205,196,186,180)),hx('#7f5d58'),hx('#98736a'),.45+.4*S.fbm(X*.1,Y*.3)-.3*(Y-60)/20,hx('#ad8a7e'))
S.shade(S.under(A(420,862),A(232,232)),hx('#9b7f7a'),hx('#b4978f'),.4+.3*S.fbm(X*.05,Y*.6))
# Acker rechts: rotbraun mit Schnee, dunkle Heidebüsche
m=S.under(A(420,862),A(240,240));n=S.fbm(X*.07+2,Y*.15)
S.shade(m,hx('#6e524d'),hx('#8c6c66'),.5+.7*(n-.5)-(Y-80)/300,hx('#bfa6a0'))
for cx,cy,rx,ry in [(700,300,70,14),(800,320,60,16),(660,330,30,8),(760,285,40,8),(845,300,30,12)]:
    d=((X-cx*f)/(rx*f))**2+((Y-cy*f)/(ry*f))**2;S.shade(d<.75+.5*S.fbm(X*.5,Y*.5),hx('#33282a'),hx('#45363a'),.3+.3*S.fbm(X,Y))
# Feldweg: Schneespuren, dunkler Mittelstreifen, Fluchtpunkt (515,235)
vx,vy=515,235
S.shade(S.poly(P([(vx-5,vy),(vx+5,vy),(800,573),(330,573)])),hx('#6f5a57'),hx('#b8a3a0'),.5+1.6*(S.fbm(X*.18,Y*.32)-.5)+.25*(Y-80)/110,hx('#ddd0cd'))
S.shade(S.poly(P([(vx-2,vy+40),(vx+3,vy+40),(600,573),(440,573)])),hx('#2e2523'),hx('#43352f'),.3+.5*S.fbm(X*.35,Y*.18))
S.shade(S.poly(P([(vx+6,vy+20),(vx+9,vy+20),(760,573),(720,573)])),hx('#9c8280'),hx('#b19896'),.5)
# dunkle Scheune links im Gegenlicht (Giebel), daneben Baumgruppe, davor dunkler Grund
S.shade(S.poly(P([(0,120),(128,78),(335,180),(380,182),(430,232),(505,250),(330,573),(0,573)])),hx('#2a2020'),hx('#362a29'),.3+.35*S.fbm(X*.12,Y*.12)-.15*(Y/191))
for cx,cy,rx,ry in [(390,190,45,40),(430,200,30,32),(355,170,25,20)]:
    d=((X-cx*f)/(rx*f))**2+((Y-cy*f)/(ry*f))**2;S.shade(d<.7+.5*S.fbm(X*.7,Y*.7),hx('#2d2324'),hx('#3f3233'),.35+.4*S.fbm(X*.8,Y*.8))
# Raureifhalme an der Wegkante
r=np.random.default_rng(3)
for _ in range(120):
    x=r.uniform(300,520)*f;y=r.uniform(300,573)*f;S.line(x,y,x+r.normal(0,.5),y-r.uniform(2,5),hx('#6a5452'),1,.6)
# orange Ruten: lange, fast gerade Gerten mit spärlichen Verzweigungen bis zum oberen Bildrand
def rod(x,y,ang,L,depth,r,col,w=1.):
    n=max(2,int(L/5));cx,cy=x,y;a=ang
    for k in range(n):
        a+=r.normal(0,.05);x1=cx+np.cos(a)*L/n;y1=cy+np.sin(a)*L/n;S.line(cx,cy,x1,y1,col,w,.95)
        if depth>0 and k>n*.25 and r.random()<.3:rod(cx,cy,a+r.choice([-1,1])*r.uniform(.25,.6),L*(1-k/n)*r.uniform(.45,.75),depth-1,r,col,.8)
        cx,cy=x1,y1
O1,O2=hx('#f0641c'),hx('#ff7a28')
r=np.random.default_rng(8)
def bush(x,y,ang,L,depth,r,col,w):
    x1=x+np.cos(ang)*L;y1=y+np.sin(ang)*L;S.line(x,y,x1,y1,col,w,.95)
    if depth==0:return
    nb=2 if r.random()<.7 else 3
    for k in range(nb):
        da=(k-(nb-1)/2)*r.uniform(.22,.45)+r.normal(0,.1)
        bush(x1,y1,ang+da,L*r.uniform(.66,.84),depth-1,r,col,max(.75,w*.7))
for x0,L,a,d in [(30,44,-.1,6),(65,52,.04,6),(110,34,-.15,5),(150,40,.12,6),(200,30,.2,5),(260,22,.1,5),(330,16,-.05,4)]:
    bush(x0*f,191,-np.pi/2+a,L,d,r,O1 if r.random()<.6 else O2,1.6)
for x in [600,610]:rod(x*f,191,-np.pi/2+.05,48,1,r,O1)
for k in range(6):rod(r.uniform(770,862)*f,r.uniform(480,560)*f,-np.pi/2+r.normal(-.05,.15),r.uniform(70,120),2,r,O1)
for k in range(5):rod(r.uniform(330,420)*f,191,-np.pi/2+r.normal(0,.12),r.uniform(20,40),1,r,O2)
S.swarm(205,38,900,46,11,.06,hx('#3a2c2d'),4)
S.paar(186,187,13,hx('#231b1a'),hx('#2f2a2e'))
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','docs','levels','entwuerfe')
im=S.img(3);im.save(os.path.join(OUT,'skizze-orange-zweige-weg.png'));side_by_side(REF+'orange-zweige-weg.jpg',im,os.path.join(OUT,'skizze-orange-zweige-weg-vergleich.png'))
