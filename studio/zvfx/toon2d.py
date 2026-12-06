"""ZEVRA flat 2D cartoon (style of Michael's 2026-12-05 reference: bold black outlines, flat colors, soft blurred
background, wordless slapstick with sound effects). Story: "ZEVRA stays clean" - a car hits a puddle, the ZEVRA guy
jumps over the splash, the hater behind him gets soaked, ZEVRA guy laughs and points.
python3 toon2d.py out.mp4"""
import cairo, math, subprocess, sys, random
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
W,H,FPS,DUR=1080,1920,30,18.5
rnd=random.Random(5)
INK=(0.07,0.05,0.06)
def hexc(h):h=h.lstrip('#');return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
GROUND=1300   # sidewalk line where feet stand
# ---------------- background (painted, blurred) ----------------
def make_bg():
    im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im)
    for y in range(H):
        u=min(1,y/1100);c=tuple(int(a+(b-a)*u) for a,b in zip((34,110,205),(200,226,245)));d.line([(0,y),(W,y)],fill=c)
    cl=Image.new('L',(W,H),0);cd=ImageDraw.Draw(cl)
    for i in range(14):
        x=rnd.randint(-200,W);y=rnd.randint(60,700);cd.ellipse([x,y,x+rnd.randint(260,520),y+rnd.randint(40,80)],fill=235)
    cl=cl.filter(ImageFilter.GaussianBlur(14));im.paste((255,255,255),(0,0),cl)
    far=Image.new('RGBA',(W,H),(0,0,0,0));fd=ImageDraw.Draw(far)
    # city skyline (blurred, far)
    x=-20
    while x<W:
        w=rnd.randint(70,150);h=rnd.randint(180,420);fd.rectangle([x,1060-h,x+w,1100],fill=(118,132,160,255))
        for wy in range(1060-h+20,1080,34):
            for wx in range(x+12,x+w-14,26):
                if rnd.random()<.5:fd.rectangle([wx,wy,wx+12,wy+16],fill=(205,214,230,255))
        x+=w+rnd.randint(4,18)
    fd.polygon([(0,1100)]+[(i*60,1060-40*math.sin(i*.9)-rnd.randint(0,30)) for i in range(20)]+[(W,1100)],fill=(46,92,58,255))
    far=far.filter(ImageFilter.GaussianBlur(7));im.paste(far,(0,0),far)
    d=ImageDraw.Draw(im)
    # grass strip, sidewalk, curb, road
    d.rectangle([0,1100,W,1180],fill=(62,128,64));
    d.rectangle([0,1180,W,1440],fill=(176,170,170));
    for x in range(-40,W,180):d.line([(x,1180),(x+60,1440)],fill=(150,144,146),width=4)
    d.rectangle([0,1440,W,1475],fill=(128,124,126));d.line([(0,1440),(W,1440)],fill=(20,16,18),width=5)
    d.rectangle([0,1475,W,H],fill=(78,76,84))
    for x in range(0,W,240):d.rectangle([x,1690,x+120,1706],fill=(236,226,140))
    for i in range(400):
        x=rnd.randint(0,W);y=rnd.randint(1490,H);d.line([(x,y),(x+rnd.randint(10,40),y)],fill=(66,64,72),width=2)
    for i in range(160):
        x=rnd.randint(0,W);y=rnd.randint(1190,1430);d.line([(x,y),(x+rnd.randint(12,50),y)],fill=(160,154,156),width=2)
    return im
bgimg=make_bg()
_KEEP=[]
def pil_to_surface(im):
    a=np.array(im.convert('RGBA'));b=a[...,[2,1,0,3]].copy();_KEEP.append(b);return cairo.ImageSurface.create_for_data(memoryview(b),cairo.FORMAT_ARGB32,W,H,W*4)
BG=pil_to_surface(bgimg)
BGB=pil_to_surface(bgimg.filter(ImageFilter.GaussianBlur(16)))
# ---------------- drawing helpers ----------------
def fill_stroke(c,col,lw=7):
    c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(lw);c.set_line_join(cairo.LINE_JOIN_ROUND);c.stroke()
def limb(c,x1,y1,x2,y2,w,col,lw=7):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgb(*INK);c.set_line_width(w+lw*2);c.move_to(x1,y1);c.line_to(x2,y2);c.stroke()
    c.set_source_rgb(*col);c.set_line_width(w);c.move_to(x1,y1);c.line_to(x2,y2);c.stroke()
def star(c,x,y,r,col=(1,1,1)):
    c.save();c.new_path()
    for i in range(10):
        a=-math.pi/2+i*math.pi/5;rr=r if i%2==0 else r*.45;c.line_to(x+math.cos(a)*rr,y+math.sin(a)*rr)
    c.close_path();c.set_source_rgb(*col);c.fill();c.restore()
HERO=dict(top=hexc('c3182b'),top2=hexc('9e1022'),pants=hexc('15151a'),skin=hexc('8a5a3c'),hair=hexc('1a120e'),shoe=(1,1,1),shoe2=hexc('d8263a'),logo=True,beanie=True,stars=True)
HATER=dict(top=hexc('b9b9bf'),top2=hexc('9a9aa2'),pants=hexc('a9a9b0'),skin=hexc('e9c2a0'),hair=hexc('d9b45a'),shoe=hexc('efefef'),shoe2=hexc('bdbdbd'),logo=False,beanie=False,stars=False)
def leg_pts(hx,hy,a_th,a_sh,L1=118,L2=118):
    kx=hx+math.sin(a_th)*L1;ky=hy+math.cos(a_th)*L1;fx=kx+math.sin(a_th-a_sh)*L2;fy=ky+math.cos(a_th-a_sh)*L2;return (kx,ky),(fx,fy)
def arm_pts(sx,sy,a_up,a_lo,L1=100,L2=92):
    ex=sx+math.sin(a_up)*L1;ey=sy+math.cos(a_up)*L1;hx=ex+math.sin(a_up+a_lo)*L2;hy=ey+math.cos(a_up+a_lo)*L2;return (ex,ey),(hx,hy)
def person(c,P,x,gy,face=1,pose=None,sc=1.0):
    """side-view rig. pose: dict th1,sh1,th2,sh2 (rad), up1,lo1,up2,lo2, lift (body y offset), mouth 0..1, eyes 'n'/'wide'/'closed', wet (0..1), tilt"""
    p=dict(th1=0,sh1=0,th2=0,sh2=0,up1=0.15,lo1=-0.3,up2=-0.15,lo2=-0.3,lift=0,mouth=0,eyes='n',wet=0,tilt=0,brow=0)
    if pose:p.update(pose)
    c.save();c.translate(x,gy-p['lift']);c.scale(face*sc,sc);c.rotate(p['tilt'])
    hip=(0,-236);sh=(6,-402)
    def draw_leg(th,s,back):
        k,f=leg_pts(hip[0],hip[1],th,s);col=P['pants'] if not back else tuple(v*.8 for v in P['pants'])
        limb(c,hip[0],hip[1],k[0],k[1],46,col);limb(c,k[0],k[1],f[0],f[1],42,col)
        if P['stars']:
            star(c,(hip[0]+k[0])/2,(hip[1]+k[1])/2,10);star(c,(k[0]+f[0])/2,(k[1]+f[1])/2,8)
        # shoe
        c.save();c.translate(f[0],f[1]);c.rotate(-(th-s)*.6);c.new_path();c.move_to(-26,-14);c.line_to(46,-12);c.curve_to(62,-10,62,14,46,14);c.line_to(-28,14);c.curve_to(-36,14,-36,-14,-26,-14);c.close_path()
        fill_stroke(c,P['shoe'],6);c.set_source_rgb(*P['shoe2']);c.rectangle(-26,4,70,6);c.fill()
        if P['stars']:star(c,8,-2,7,P['shoe2'])
        c.restore()
    def draw_arm(up,lo,back,point=False):
        e,h=arm_pts(sh[0],sh[1]+8,up,lo);col=P['top'] if not back else P['top2']
        limb(c,sh[0],sh[1]+8,e[0],e[1],40,col);limb(c,e[0],e[1],h[0],h[1],36,col)
        c.new_path();c.arc(h[0],h[1],17,0,2*math.pi);fill_stroke(c,P['skin'],6)
        if point:
            ang=up+lo;fx=h[0]+math.sin(ang)*30;fy=h[1]+math.cos(ang)*30;limb(c,h[0],h[1],fx,fy,9,P['skin'],5)
    draw_arm(p['up2'],p['lo2'],True);draw_leg(p['th2'],p['sh2'],True)
    # torso (hoodie)
    c.new_path();c.move_to(-46,-410);c.curve_to(-58,-360,-56,-280,-50,-226);c.line_to(52,-226);c.curve_to(60,-290,62,-360,48,-412);c.curve_to(20,-424,-20,-424,-46,-410);c.close_path()
    fill_stroke(c,P['top'])
    c.set_source_rgba(0,0,0,.12);c.rectangle(-50,-246,102,20);c.fill()
    # hood bump on back
    c.new_path();c.move_to(-44,-410);c.curve_to(-80,-420,-80,-370,-50,-360);fill_stroke(c,P['top2'],6)
    if P['logo']:
        c.save();c.select_font_face('Montserrat Thin Black',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD);c.set_font_size(26)
        if face<0:c.scale(-1,1);c.translate(-10,0)
        c.move_to(-26,-330);c.text_path('ZEVRA');c.set_source_rgb(*INK);c.set_line_width(6);c.stroke_preserve();c.set_source_rgb(1,1,1);c.fill()
        for dx,hh in ((-20,14),(-2,22),(18,12),(34,18)):c.rectangle(dx,-328,5,hh);c.fill()
        c.restore()
    draw_leg(p['th1'],p['sh1'],False)
    # head
    hx,hy=10,-470
    c.new_path();c.rectangle(-8,-430,26,24);c.set_source_rgb(*P['skin']);c.fill()
    c.new_path();c.arc(hx,hy,52,0,2*math.pi);fill_stroke(c,P['skin'])
    # ear
    c.new_path();c.arc(hx-14,hy+4,12,0,2*math.pi);fill_stroke(c,P['skin'],5)
    if P['beanie']:
        c.new_path();c.move_to(hx-56,hy-6);c.curve_to(hx-58,hy-70,hx+50,hy-80,hx+58,hy-10);c.close_path();fill_stroke(c,hexc('16161b'))
        c.new_path();c.rectangle(hx-58,hy-22,118,22);fill_stroke(c,hexc('24242b'),5)
        c.set_source_rgb(*hexc('e3121b'));c.select_font_face('Montserrat Thin Black',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD);c.set_font_size(18);c.move_to(hx+10,hy-5);c.show_text('Z')
    else:
        c.new_path();c.move_to(hx-56,hy-2);c.curve_to(hx-60,hy-74,hx+60,hy-70,hx+56,hy-24);c.curve_to(hx+20,hy-40,hx-20,hy-30,hx-56,hy-2);c.close_path();fill_stroke(c,P['hair'],6)
    # eye
    ex,ey=hx+28,hy-10
    if p['eyes']=='closed':
        c.set_source_rgb(*INK);c.set_line_width(5);c.move_to(ex-10,ey);c.curve_to(ex-4,ey+6,ex+4,ey+6,ex+10,ey);c.stroke()
    else:
        r=13 if p['eyes']=='wide' else 10
        c.new_path();c.arc(ex,ey,r,0,2*math.pi);fill_stroke(c,(1,1,1),4);c.new_path();c.arc(ex+4,ey+1,5 if r==10 else 4,0,2*math.pi);c.set_source_rgb(*INK);c.fill()
    c.set_source_rgb(*INK);c.set_line_width(6);c.move_to(ex-12,ey-18-p['brow']);c.line_to(ex+12,ey-22-p['brow']);c.stroke()
    # nose
    c.new_path();c.move_to(hx+48,hy-2);c.curve_to(hx+66,hy+6,hx+62,hy+18,hx+46,hy+16);fill_stroke(c,P['skin'],5)
    # mouth
    mo=p['mouth']
    if mo>0.05:
        c.new_path();c.move_to(hx+18,hy+26);c.curve_to(hx+26,hy+30+28*mo,hx+44,hy+30+24*mo,hx+48,hy+24);c.close_path();fill_stroke(c,hexc('5a1f28'),5)
    else:
        c.set_source_rgb(*INK);c.set_line_width(5);c.move_to(hx+20,hy+26);c.curve_to(hx+30,hy+34,hx+40,hy+34,hx+46,hy+24);c.stroke()
    draw_arm(p['up1'],p['lo1'],False,p.get('point',False))
    # wet: brown stains + drips
    if p['wet']>0:
        r2=random.Random(9);c.set_source_rgba(.42,.30,.18,.85*p['wet'])
        for i in range(26):
            c.new_path();c.arc(r2.uniform(-50,50),r2.uniform(-520,-20),r2.uniform(8,22),0,2*math.pi);c.fill()
    c.restore()
def walk_pose(ph,amp=1.0):
    s=math.sin(ph);return dict(th1=.42*s*amp,sh1=max(0,-math.sin(ph))*.7*amp,th2=-.42*s*amp,sh2=max(0,math.sin(ph))*.7*amp,
        up1=-.5*s*amp,lo1=-.35,up2=.5*s*amp,lo2=-.35,lift=abs(math.sin(ph))*8)
def car(c,x,y,sc=1.0):
    c.save();c.translate(x,y);c.scale(sc,sc)
    c.new_path();c.move_to(-260,-40);c.line_to(-250,-110);c.line_to(-160,-118);c.line_to(-100,-200);c.line_to(110,-200);c.line_to(180,-118);c.line_to(260,-100);c.line_to(268,-40);c.close_path();fill_stroke(c,hexc('2a5bd7'),8)
    for x0,x1 in((-88,0),(18,102)):
        c.new_path();c.move_to(x0,-186);c.line_to(x1,-186);c.line_to(x1+(40 if x1>50 else 0),-124);c.line_to(x0-(46 if x0<0 else 0),-124);c.close_path();fill_stroke(c,hexc('bfe3ff'),6)
    c.new_path();c.rectangle(246,-96,18,18);fill_stroke(c,hexc('ffe27a'),4)
    for wx in(-160,160):
        c.new_path();c.arc(wx,-36,46,0,2*math.pi);fill_stroke(c,hexc('1d1d22'),8);c.new_path();c.arc(wx,-36,20,0,2*math.pi);fill_stroke(c,hexc('9a9aa2'),5)
    c.restore()
# splash particles
SPL=[(rnd.uniform(-1,1),rnd.uniform(.6,1.3),rnd.uniform(10,26),rnd.random()) for _ in range(90)]
def splash(c,t0,t,x,y):
    dt=t-t0
    if dt<0 or dt>1.5:return
    for vx,vy,r,k in SPL:
        px=x+vx*420*dt-260*dt*(.5+k*.5);py=y-vy*1200*dt+1100*dt*dt
        if py>y+40:continue
        col=(.45+k*.1,.36+k*.12,.24+k*.18)
        c.new_path();c.arc(px,py,r*(1-dt*.4),0,2*math.pi);c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(3);c.stroke()
    # big sheet
    if dt<.7:
        h=520*math.sin(dt/.7*math.pi);c.new_path();c.move_to(x-220,y);c.curve_to(x-200,y-h*.8,x-60,y-h,x+40,y-h*.6);c.curve_to(x+80,y-h*.3,x+60,y,x+40,y);c.close_path()
        c.set_source_rgba(.45,.37,.26,.9);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(6);c.stroke()
def lerp(a,b,u):return a+(b-a)*u
def ease(u):u=max(0,min(1,u));return u*u*(3-2*u)
LAUGH=[];NOO=[]
def frame(t):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);c=cairo.Context(s)
    if 4.2<=t<5.6:
        # close-up: hero face, eyes widen, car sound
        c.set_source_surface(BGB,0,0);c.paint()
        k=ease((t-4.2)/.4);c.save();c.translate(540,1300);c.scale(2.6,2.6)
        person(c,HERO,-60,250,1,dict(eyes='wide' if t>4.6 else 'n',brow=8 if t>4.6 else 0,mouth=.5 if t>4.8 else 0,up1=.1,up2=-.1))
        c.restore()
        # headlights glare from right
        g=cairo.RadialGradient(1080,1250,10,1080,1250,500);g.add_color_stop_rgba(0,1,1,.8,.6*k);g.add_color_stop_rgba(1,1,1,.8,0);c.set_source(g);c.paint()
        return s
    Z=1.5;hxcam=lerp(140,560,min(1,t/4.2)) if t<4.2 else (620 if t<9 else 600)
    fx=min(max(hxcam-60,540/Z),W-540/Z);fy=1180-(330*math.sin(math.pi*(t-5.9)/1.8) if 5.9<t<7.7 else 0)
    c.save();c.translate(540,1060);c.scale(Z,Z);c.translate(-fx,-fy)
    c.set_source_surface(BG,0,0);c.paint()
    # puddle
    if t<6.3:
        c.new_path();c.save();c.translate(700,1470);c.scale(1,.22);c.arc(0,0,170,0,2*math.pi);c.restore();c.set_source_rgb(*hexc('5b6f8c'));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(4);c.stroke()
    # hero
    if t<4.2:
        hx=lerp(140,560,t/4.2);person(c,HERO,hx,GROUND,1,walk_pose(t*6.4))
    elif t<9:
        u=(t-5.6);hx=560+min(u,1.8)*60
        if t<5.9: pose=dict(th1=.3,sh1=.8,th2=-.2,sh2=.9,lift=-20,up1=-.6,up2=.6)
        elif t<7.7:
            v=(t-5.9)/1.8;lift=430*math.sin(math.pi*v);pose=dict(th1=1.1,sh1=1.9,th2=.8,sh2=1.8,lift=lift,up1=-2.4,lo1=-.2,up2=2.4,lo2=.2,tilt=-.25*math.sin(math.pi*v),mouth=.4,eyes='n')
        else:
            pose=dict(th1=.3,sh1=.7,th2=-.3,sh2=.6,lift=-10,up1=-.8,up2=.8)
        person(c,HERO,hx,GROUND,1,pose)
    else:
        hx=720
        if t<11.4: pose=dict(up1=-.2,lo1=-1.9,up2=.2)   # brushes shoulder
        else:
            la=math.sin(t*16)*.08;pose=dict(up1=1.55,lo1=.1,point=True,mouth=.55+.35*abs(math.sin(t*14)),eyes='closed',tilt=la,lift=abs(math.sin(t*14))*6)
        person(c,HERO,hx,GROUND,-1 if t>=10.4 else 1,pose)
    # hater (behind, left)
    if t>=1.2:
        if t<6.3:
            xx=lerp(-120,420,(t-1.2)/5.1);person(c,HATER,xx,GROUND,1,walk_pose(t*6.0,.9))
        else:
            wet=min(1,(t-6.35)/.25);xx=420
            if t<9:pose=dict(eyes='wide',mouth=.9 if t<8.6 else .3,wet=wet,up1=-2.6,lo1=-.3,up2=2.6,lo2=.3,brow=10,th1=.1,th2=-.1)
            else:pose=dict(eyes='n',mouth=.15,wet=1,up1=.3,up2=-.3,brow=-6,tilt=.05)
            person(c,HATER,xx,GROUND,1,pose)
            if wet>0:
                r2=random.Random(int(t*30));c.set_source_rgba(.42,.30,.18,.9)
                for i in range(10):
                    dx=r2.uniform(-60,60);dy=(t*300+i*40)%220;c.new_path();c.arc(xx+dx,GROUND-260+dy,5,0,2*math.pi);c.fill()
    # car (foreground road) right->left
    if 5.0<t<8.2:
        cx=lerp(1500,-600,(t-5.0)/3.2);car(c,cx,1660,1.15)
    splash(c,6.2,t,690,1470)
    c.restore()
    # end card
    if t>15.3:
        e=ease((t-15.3)/.6);c.set_source_rgba(0,0,0,.6*e);c.paint()
        c.select_font_face('Montserrat Thin Black',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
        for txt,size,y,col in(('ZEVRA',170,860,(1,1,1)),('STAYS CLEAN.',88,990,hexc('e3121b')),('ZEVRAATHLETICS.STORE',58,1110,(1,1,1))):
            c.set_font_size(size);xb,yb,w,h,_,_=c.text_extents(txt);c.move_to(540-w/2-xb,y);c.text_path(txt);c.set_source_rgba(0,0,0,e);c.set_line_width(10);c.stroke_preserve();c.set_source_rgba(*col,e);c.fill()
    if t<.4:c.set_source_rgba(0,0,0,1-t/.4);c.paint()
    return s
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '/tmp/toon_v.mp4'
    if len(sys.argv)>2 and sys.argv[2]=='stills':
        for t in [1,3.5,4.9,6.0,6.6,7.4,8.5,10,12,13.5,16.5]:
            s=frame(t);s.write_to_png(f'/tmp/tn_{t}.png')
        sys.exit()
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for i in range(int(DUR*FPS)):
        ff.stdin.write(bytes(frame(i/FPS).get_data()))
    ff.stdin.close();ff.wait();print('done')
