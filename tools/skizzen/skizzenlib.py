import numpy as np
import os
REF=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','docs','referenzen')+os.sep
from PIL import Image, ImageDraw
B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16+1/32
def hx(s):s=s.lstrip('#');return np.array([int(s[i:i+2],16) for i in (0,2,4)],float)
class Sc:
    def __init__(s,W,H,seed=1):
        s.W,s.H=W,H;s.a=np.zeros((H,W,3));s.yy,s.xx=np.mgrid[0:H,0:W].astype(float);s.r=np.random.default_rng(seed)
        g=np.random.default_rng(seed+7).random((97,97));s.g=g
    def vn(s,x,y):
        g=s.g;xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);fx=x-xi;fy=y-yi;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy)
        a=g[yi%97,xi%97];b=g[yi%97,(xi+1)%97];c=g[(yi+1)%97,xi%97];d=g[(yi+1)%97,(xi+1)%97];return a+(b-a)*fx+(c-a)*fy+(a-b-c+d)*fx*fy
    def fbm(s,x,y):return s.vn(x,y)*.55+s.vn(x*2.1+5,y*2.1+3)*.3+s.vn(x*4.3+9,y*4.3+1)*.15
    def wob(s,x,y,amp):
        # weicher Versatz für Ränder: zwei Rauschoktaven, damit nichts lineal-gerade wirkt
        return amp*((s.vn(x*.11+3,y*.11)-.5)*1.6+(s.vn(x*.37,y*.37+9)-.5)*.7)
    def poly(s,pts,amp=2.4):
        out=[];n=len(pts)
        for i in range(n):
            (x0,y0),(x1,y1)=pts[i],pts[(i+1)%n];L=max(1,int(np.hypot(x1-x0,y1-y0)/2))
            for k in range(L):
                t=k/L;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t
                inside_img=0<x<s.W-1 and 0<y<s.H-1
                out.append((x+(s.wob(x,y+50,amp) if inside_img else 0),y+(s.wob(x+50,y,amp) if inside_img else 0)))
        m=Image.new('L',(s.W,s.H),0);ImageDraw.Draw(m).polygon(out,fill=255);return np.array(m)>0
    def under(s,xs,ys,bottom=None):
        """Fläche unter einer Kurve (Kammlinie) bis zum unteren Rand."""
        top=np.interp(s.xx[0],xs,ys);top=top+s.wob(s.xx[0],top*2,2.2);m=s.yy>=top[None,:]
        if bottom is not None:m&=s.yy<np.interp(s.xx[0],xs,bottom)[None,:]
        return m
    def shade(s,m,c0,c1,t,c2=None):
        """Zwei bis drei Farben, Übergang mit Bayer-Raster wie im Spiel; t 0..1 pro Pixel."""
        th=B[s.yy.astype(int)%4,s.xx.astype(int)%4];t=np.clip(t,0,1)
        if c2 is None:col=np.where((t>th)[...,None],c1,c0)
        else:
            u=t*2;lo=np.where((np.clip(u,0,1)>th)[...,None],c1,c0);hi=np.where((np.clip(u-1,0,1)>th)[...,None],c2,c1)
            col=np.where((u<1)[...,None],lo,hi)
        s.a[m]=col[m]
    def put(s,x,y,c,al=1.):
        x=int(round(x));y=int(round(y))
        if 0<=x<s.W and 0<=y<s.H:s.a[y,x]=s.a[y,x]*(1-al)+np.asarray(c)*al
    def line(s,x0,y0,x1,y1,c,w=1.,al=1.,bow=None):
        n=int(max(abs(x1-x0),abs(y1-y0)))+1;r=max(1,int(round(w)))
        L=np.hypot(x1-x0,y1-y0)+1e-6;nx,ny=-(y1-y0)/L,(x1-x0)/L
        b=(s.vn(x0*.7+y1*.3,y0*.5)-.5)*L*.08 if bow is None else bow
        for k in range(n+1):
            t=k/n;bb=b*4*t*(1-t)
            x=x0+(x1-x0)*t+nx*bb;y=y0+(y1-y0)*t+ny*bb
            if w<1:s.put(x,y,c,al*w*1.3);continue
            for dx in range(r):s.put(x+dx-(r>>1),y,c,al)
    def swarm(s,cx,cy,n,sx,sy,ang,c,seed,lobes=3):
        r=np.random.default_rng(seed);cs=[(r.normal(0,sx*.5),r.normal(0,sy*.4),sx*r.uniform(.5,.9),sy*r.uniform(.4,.8)) for _ in range(lobes)]
        ca,sa=np.cos(ang),np.sin(ang)
        for _ in range(n):
            ox,oy,a,b=cs[r.integers(lobes)];u=r.normal(0,a*.45)+ox;v=r.normal(0,b*.45)+oy;s.put(cx+u*ca-v*sa,cy+u*sa+v*ca,c,.8)
    def snow(s,n,c,seed=3):
        r=np.random.default_rng(seed)
        for _ in range(n):s.put(r.random()*s.W,r.random()*s.H,c,.75)
    def paar(s,x,yfoot,h,c1,c2):
        # kleine Silhouette des Paars (nur Platzhalter in der Skizze), Rücken zum Betrachter
        w=max(2,round(h*.28))
        for k,(dx,hh,c) in enumerate([(0,h,c1),(w+1,h*.9,c2)]):
            x0=int(x+dx);top=int(yfoot-hh)
            for y in range(top,int(yfoot)):
                u=(y-top)/hh;ww=w*(0.55 if u<.16 else 1 if u<.86 else .8)
                for xx in range(int(x0-ww/2),int(x0+ww/2)+1):s.put(xx,y,c)
    def img(s,sc=3):return Image.fromarray(np.clip(s.a,0,255).astype(np.uint8)).resize((s.W*sc,s.H*sc),Image.NEAREST)
def side_by_side(ref,pix,out):
    r=Image.open(ref).convert('RGB');r=r.resize((round(r.width*pix.height/r.height),pix.height))
    o=Image.new('RGB',(r.width+pix.width+16,pix.height),(246,244,240));o.paste(r,(0,0));o.paste(pix,(r.width+16,0));o.save(out)
