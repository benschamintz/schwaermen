import math, random, os
from PIL import Image, ImageDraw
W, H = 320, 180
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "levels", "entwuerfe")
os.makedirs(OUT, exist_ok=True)
BAYER = [[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]

def hx(s): s=s.lstrip('#'); return tuple(int(s[i:i+2],16) for i in (0,2,4))
def lerp(a,b,t): return tuple(int(round(a[i]+(b[i]-a[i])*t)) for i in range(3))
def layer(): return Image.new("RGBA",(W,H),(0,0,0,0))

def dither_grad(img, y0, y1, stops, x0=0, x1=W):
    px = img.load(); n=len(stops)
    for y in range(y0,y1):
        t=(y-y0)/max(1,(y1-y0-1)); v=t*(n-1); i=min(int(v),n-2); f=v-i
        for x in range(x0,x1):
            c = stops[i+1] if f*16 > BAYER[y%4][x%4]+0.5 else stops[i]
            px[x,y]=c+(255,)

def blob(img, cx, cy, rx, ry, col, rnd, rough=0.35, dith=None):
    px=img.load()
    for y in range(int(cy-ry-2), int(cy+ry+2)):
        for x in range(int(cx-rx-2), int(cx+rx+2)):
            if 0<=x<W and 0<=y<H:
                d=((x-cx)/rx)**2+((y-cy)/ry)**2
                if d < 1 - rough*0.5 + rnd.random()*rough:
                    c=col
                    if dith and d>0.55 and BAYER[y%4][x%4] < 6: c=dith
                    px[x,y]=c+(255,)

def swarm(img, cx, cy, n, sx, sy, ang, col, rnd, lobes=3):
    px=img.load(); centers=[]
    for k in range(lobes):
        centers.append((rnd.gauss(0,sx*0.5), rnd.gauss(0,sy*0.4), sx*rnd.uniform(0.5,0.9), sy*rnd.uniform(0.4,0.8)))
    ca, sa = math.cos(ang), math.sin(ang)
    for _ in range(n):
        ox,oy,a,b = rnd.choice(centers)
        u,v = rnd.gauss(0,a*0.45), rnd.gauss(0,b*0.45)
        u+=ox; v+=oy
        x=int(cx+u*ca-v*sa); y=int(cy+u*sa+v*ca)
        if 0<=x<W and 0<=y<H: px[x,y]=col+(255,)

def comp(layers):
    base=Image.new("RGBA",(W,H),(0,0,0,255))
    for l in layers: base=Image.alpha_composite(base,l)
    return base

def save(img, name, scale):
    img.resize((W*scale,H*scale), Image.NEAREST).save(f"{OUT}/{name}.png")

def save_layer(img, name, bg):
    b=Image.new("RGBA",(W,H),hx(bg)+(255,))
    # checker hint for transparency
    px=b.load()
    for y in range(H):
        for x in range(W):
            if ((x//8)+(y//8))%2: px[x,y]=lerp(hx(bg),(255,255,255),0.35)+(255,)
    save(Image.alpha_composite(b,img),name,2)

# ---------------- Level 1: Kopfweiden am Fluss ----------------
def kopfweiden(state):
    rnd=random.Random(11)
    P={
     "morgen":dict(sky=["#C9C6BF","#D2CFC8","#DBD8D0","#E1DDD3"], fog=0.85, far="#B7B3A8", water="#A19C90", willow="#8E4A3C", tip="#A9604C", snow="#ECE9E3", shade="#D6D3CC", ink="#3C3A36", bird="#4A4743", sun=None),
     "mittag":dict(sky=["#B9BAB6","#C6C6C0","#D2D0C8","#DCD9D0"], fog=0.55, far="#A9A598", water="#928F84", willow="#86402F", tip="#B0654D", snow="#F1EEE8", shade="#D3D1CB", ink="#2F2D2A", bird="#2B2A28", sun=None),
     "abend":dict(sky=["#6F6C78","#9A8F93","#C3A99E","#D9BFA4"], fog=0.35, far="#7E7578", water="#7C7270", willow="#6E3328", tip="#C77A55", snow="#D8CFCB", shade="#B4ABAE", ink="#231F1F", bird="#1E1B1B", sun="#E9C49A"),
    }[state]
    sky=layer(); dither_grad(sky,0,90,[hx(c) for c in P["sky"]])
    if P["sun"]:
        blob(sky,250,70,14,10,hx(P["sun"]),rnd,0.1)
    fogc=hx(P["sky"][-1])
    far=layer()
    for depth,(cnt,ybase,ry) in enumerate([(9,80,10),(7,84,14),(6,86,18)]):
        t=P["fog"]*(1-depth*0.28)
        col=lerp(hx(P["far"]),fogc,max(0,min(1,t)))
        dcol=lerp(col,fogc,0.3)
        r2=random.Random(30+depth)
        for i in range(cnt):
            cx=160+r2.uniform(-10,150) if depth<2 else r2.uniform(150,320)
            if depth==0 and i<3: cx=r2.uniform(0,60)
            rx=r2.uniform(10,18)+depth*3; h=ry+r2.uniform(-3,5)
            blob(far,cx,ybase-h*0.7,rx,h,col,r2,0.4,dcol)
            for tx in range(int(cx-1),int(cx+1)): ImageDraw.Draw(far).line([(tx,ybase-h*0.3),(tx,ybase)],fill=col+(255,))
    # far bank
    bank=layer(); d=ImageDraw.Draw(bank)
    d.rectangle([0,84,W,88],fill=hx(P["snow"])+(255,))
    d.line([(0,88),(W,88)],fill=hx(P["shade"])+(255,))
    # willows on far bank
    wl=layer(); dw=ImageDraw.Draw(wl)
    r3=random.Random(5)
    for i,x in enumerate([14,36,60,82,104,124]):
        base=88; th=r3.randint(9,13); top=base-th
        dw.rectangle([x-2,top,x+2,base],fill=hx(P["ink"])+(255,))
        dw.rectangle([x-3,top-2,x+3,top+1],fill=hx(P["ink"])+(255,))
        for k in range(26):
            a=-math.pi/2+r3.uniform(-1.25,1.25); L=r3.uniform(10,22)
            bend=r3.uniform(-0.15,0.15)
            pts=[]
            for s in range(0,int(L)):
                aa=a+bend*s/L
                pts.append((x+math.cos(aa)*s, top-1+math.sin(aa)*s))
            for j,p in enumerate(pts):
                c=hx(P["tip"]) if j>len(pts)*0.7 else hx(P["willow"])
                xx,yy=int(p[0]),int(p[1])
                if 0<=xx<W and 0<=yy<H: wl.putpixel((xx,yy),c+(255,))
    # swarm
    sw=layer()
    pos={"morgen":(205,32,0.3),"mittag":(185,26,-0.2),"abend":(150,38,0.15)}[state]
    swarm(sw,pos[0],pos[1],700,48,14,pos[2],hx(P["bird"]),random.Random(7))
    above=comp([sky,far,bank,wl,sw])
    # water with reflection
    wat=layer(); wp=wat.load(); ap=above.load()
    axis=88; near=lambda x: 138 - int(10*math.sin(x/60)) - int(x*0.06)
    for x in range(W):
        for y in range(axis+1, near(x)):
            ry=2*axis-y; off=int(round(math.sin(y*0.9+x*0.05)*1.2*(y-axis)/40))
            sx=min(W-1,max(0,x+off))
            if 0<=ry<H:
                rc=ap[sx,ry][:3]; t=0.55+(y-axis)/220
                c=lerp(rc,hx(P["water"]),min(0.85,t))
            else: c=hx(P["water"])
            if (y-axis)%7==3 and BAYER[y%4][x%4]<4: c=lerp(c,hx(P["sky"][-1]),0.35)
            wp[x,y]=c+(255,)
    # boat
    bt=layer(); db=ImageDraw.Draw(bt); bx,by=150,112
    db.polygon([(bx-22,by),(bx+24,by),(bx+20,by+3),(bx-18,by+3)],fill=hx(P["ink"])+(255,))
    db.rectangle([bx+4,by-6,bx+7,by-1],fill=hx(P["ink"])+(255,))
    db.rectangle([bx+4,by-9,bx+7,by-7],fill=lerp(hx(P["ink"]),(80,70,60),0.3)+(255,))
    db.line([(bx+8,by-5),(bx+40,by-10)],fill=hx(P["ink"])+(255,))
    db.line([(bx-14,by-4),(bx-14,by+18)],fill=hx(P["ink"])+(255,))
    for k in range(4): db.point((bx-22+k*12,by+5),fill=lerp(hx(P["water"]),hx(P["ink"]),0.5)+(255,))
    # near bank + reeds
    nb=layer(); npx=nb.load(); r4=random.Random(9)
    for x in range(W):
        for y in range(near(x),H):
            c=hx(P["snow"])
            if y-near(x)<2: c=hx(P["shade"])
            elif y-near(x)<6 and BAYER[y%4][x%4]<5: c=hx(P["shade"])
            elif r4.random()<0.015: c=hx(P["shade"])
            npx[x,y]=c+(255,)
    dn=ImageDraw.Draw(nb)
    for k in range(40):
        x=r4.choice([r4.randint(250,315),r4.randint(0,40)]); y0=near(x)+r4.randint(0,6); hgt=r4.randint(5,14)
        dn.line([(x,y0),(x+r4.randint(-2,2),y0-hgt)],fill=lerp(hx(P["willow"]),hx(P["ink"]),0.4)+(255,))
    for x,h in [(270,22),(282,16)]:
        dn.line([(x,near(x)+4),(x,near(x)+4-h)],fill=hx(P["ink"])+(255,))
    layers={"himmel":sky,"ferne":comp([far,bank]) if False else Image.alpha_composite(far,bank),"weiden":wl,"wasser":Image.alpha_composite(wat,bt),"ufer":nb,"schwarm":sw}
    full=comp([sky,far,bank,wl,wat,bt,nb,sw])
    return full,layers

# ---------------- Level 2: Hüttendorf ----------------
def huettendorf(state):
    P={
     "morgen":dict(sky=["#9C98A0","#B3ABAB","#CDBDB3","#E0CDBF"], snow="#F3F0EC", shade="#D8D3D2", wood="#3D322C", wood2="#4A3E36", grass="#B5703A", grass2="#93572C", birch="#DAD6CF", tree="#6B6366", bird="#2B2A28", win=None, smoke=False, flakes=0),
     "mittag":dict(sky=["#7F7C78","#8D8A85","#9D9993","#ACA8A1"], snow="#F4F2EE", shade="#D9D6D0", wood="#3A302A", wood2="#473B33", grass="#B5703A", grass2="#94592E", birch="#E1DED8", tree="#5C5650", bird="#2B2A28", win=None, smoke=False, flakes=420),
     "abend":dict(sky=["#2E3444","#3E4556","#525A6C","#6B6F7C"], snow="#B9C0CC", shade="#9099AA", wood="#211C1B", wood2="#2B2422", grass="#7A4E33", grass2="#5E3A26", birch="#A9AEB8", tree="#2C3040", bird="#141413", win="#F2B35A", smoke=True, flakes=0),
    }[state]
    sky=layer(); dither_grad(sky,0,96,[hx(c) for c in P["sky"]])
    far=layer(); df=ImageDraw.Draw(far); r=random.Random(3)
    for i in range(14):
        x=r.randint(232,320); h=r.randint(14,26)
        df.line([(x,96),(x,96-h)],fill=hx(P["tree"])+(255,))
        for k in range(10):
            a=-math.pi/2+r.uniform(-0.9,0.9); L=r.uniform(4,10); y0=96-h*r.uniform(0.5,1)
            df.line([(x,y0),(x+math.cos(a)*L,y0+math.sin(a)*L)],fill=lerp(hx(P["tree"]),hx(P["sky"][-1]),0.35)+(255,))
    ground=layer(); gp=ground.load()
    for y in range(96,H):
        for x in range(W):
            c=hx(P["snow"])
            if y<99 or (BAYER[y%4][x%4]<1 and (x*7+y*3)%23<4): c=hx(P["shade"])
            gp[x,y]=c+(255,)
    huts=layer(); dh=ImageDraw.Draw(huts)
    win_spots=[]; chimneys=[]
    def hut(x0,x1,y_roof,y_eave,y_base,gable_w,win=True):
        # wall
        for y in range(y_eave,y_base):
            c=hx(P["wood"]) if (y-y_eave)%3 else hx(P["wood2"])
            dh.line([(x0,y),(x1,y)],fill=c+(255,))
        # gable end on right (darker)
        dh.polygon([(x1,y_eave),(x1+gable_w,y_eave+2),(x1+gable_w,y_base),(x1,y_base)],fill=lerp(hx(P["wood"]),(0,0,0),0.25)+(255,))
        # snow roof
        dh.polygon([(x0-4,y_eave+1),(x1+2,y_eave+1),(x1+gable_w+3,y_roof+ (y_eave-y_roof)//2),(x1-6,y_roof),(x0+4,y_roof)],fill=hx(P["snow"])+(255,))
        dh.line([(x0-4,y_eave+1),(x1+2,y_eave+1)],fill=hx(P["shade"])+(255,))
        dh.line([(x0-4,y_eave+2),(x1+2,y_eave+2)],fill=lerp(hx(P["shade"]),hx(P["wood"]),0.5)+(255,))
        if win:
            for wx in range(x0+10,x1-8,28):
                win_spots.append((wx,y_eave+(y_base-y_eave)//2-2))
        chimneys.append((x0+(x1-x0)//3,y_roof))
    hut(-6,96,58,74,118,10)
    hut(116,196,70,82,114,8)
    hut(214,240,84,90,104,5,False)
    hut(262,320,80,88,112,6)
    if P["win"]:
        for wx,wy in win_spots:
            dh.rectangle([wx-1,wy-1,wx+5,wy+4],fill=lerp(hx(P["win"]),hx(P["wood"]),0.6)+(255,))
            dh.rectangle([wx,wy,wx+4,wy+3],fill=hx(P["win"])+(255,))
            dh.line([(wx+2,wy),(wx+2,wy+3)],fill=lerp(hx(P["win"]),hx(P["wood"]),0.5)+(255,))
            # glow on snow
            for k in range(6):
                for j in range(3):
                    gx,gy=wx-1+k,118+j if wx<100 else 114+j
                    if 0<=gx<W and BAYER[gy%4][gx%4]<8-j*3: huts.putpixel((gx,gy),lerp(hx(P["snow"]),hx(P["win"]),0.45)+(255,))
    # fence foreground left diagonal
    fence=layer(); dfe=ImageDraw.Draw(fence)
    for i in range(22):
        x=2+i*6; yb=128+int(i*0.4); h=16-int(i*0.3)
        dfe.rectangle([x,yb-h,x+2,yb],fill=lerp(hx(P["wood2"]),(120,115,110),0.35)+(255,))
        dfe.point((x+1,yb-h-1),fill=hx(P["snow"])+(255,))
    dfe.line([(0,121),(135,128)],fill=lerp(hx(P["wood2"]),(120,115,110),0.25)+(255,))
    # rust grass
    gr=layer(); dg=ImageDraw.Draw(gr); r5=random.Random(12)
    for k in range(900):
        x=r5.randint(0,250); band=118+int(x*0.12)
        y=band+r5.randint(-6,18)
        if x>200 and r5.random()<0.6: continue
        h=r5.randint(3,10); lean=r5.choice([-1,0,0,1])
        dg.line([(x,y),(x+lean,y-h)],fill=hx(r5.choice([P["grass"],P["grass2"]]))+(255,))
    # birch
    bi=layer(); db=ImageDraw.Draw(bi); bx=168
    db.rectangle([bx,40,bx+1,124],fill=hx(P["birch"])+(255,))
    for y in range(44,124,7): db.point((bx,y),fill=hx(P["wood"])+(255,))
    r6=random.Random(4)
    def branch(x,y,a,L,depth):
        if depth==0 or L<2: return
        x2=x+math.cos(a)*L; y2=y+math.sin(a)*L
        db.line([(x,y),(x2,y2)],fill=lerp(hx(P["tree"]),hx(P["birch"]),0.2)+(255,))
        branch(x2,y2,a+r6.uniform(-0.6,-0.15),L*0.72,depth-1)
        branch(x2,y2,a+r6.uniform(0.15,0.6),L*0.72,depth-1)
    for y in range(44,96,6):
        branch(bx,y,-math.pi/2+r6.choice([-1,1])*r6.uniform(0.5,1.1),r6.uniform(6,11),4)
    # smoke
    sm=layer()
    if P["smoke"]:
        r7=random.Random(2)
        for cx,cy in chimneys[:2]+chimneys[3:]:
            for k in range(30):
                t=k/30; x=cx+int(t*18+math.sin(t*6)*3); y=cy-2-int(t*40)
                rad=1+t*5
                blob(sm,x,y,rad,rad*0.8,lerp(hx(P["sky"][2]),(200,200,205),0.4-0.3*t),r7,0.6)
    # swarm
    sw=layer()
    pos={"morgen":(110,28,0.25),"mittag":(220,30,-0.3),"abend":(120,40,0.05)}[state]
    swarm(sw,pos[0],pos[1],650,44,12,pos[2],hx(P["bird"]),random.Random(21))
    # birds on roof ridge
    for x in range(10,80,5): sw.putpixel((x,57),hx(P["bird"])+(255,))
    # snowfall
    fl=layer(); r8=random.Random(15)
    for k in range(P["flakes"]):
        x,y=r8.randint(0,W-1),r8.randint(0,H-1)
        fl.putpixel((x,y),(255,255,255,230))
        if r8.random()<0.15 and x+1<W: fl.putpixel((x+1,y),(255,255,255,200))
    full=comp([sky,far,ground,huts,sm,bi,gr,fence,sw,fl])
    layers={"himmel":sky,"ferne":far,"huetten":Image.alpha_composite(huts,sm),"birke":bi,"vordergrund":Image.alpha_composite(gr,fence),"schwarm":sw}
    return full,layers

for lvl,fn in [("kopfweiden",kopfweiden),("huettendorf",huettendorf)]:
    for st in ["morgen","mittag","abend"]:
        full,layers=fn(st)
        save(full,f"{lvl}-{st}",4)
        if st=="mittag":
            for name,l in layers.items(): save_layer(l,f"{lvl}-ebene-{name}","#D8D4CC")
print(sorted(os.listdir(OUT)))
