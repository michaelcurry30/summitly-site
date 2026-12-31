import subprocess,os,html
from playwright.sync_api import sync_playwright
from data import P
O='/home/claude/planners/out/'
K={'d':('Daily Habit Builder','#2E4A3D','#D98E5F','#EEF3EE',O+'1_Daily_Habit_Builder_Letter.pdf','1_Daily_Habit_Builder-01'),
'c':('Calm Mind Journal','#1F4B55','#8E7CC3','#EAF3F4',O+'2_Calm_Mind_Journal_Letter.pdf','2_Calm_Mind_Journal-01'),
'b':('Business Builder','#22252B','#C8993B','#F6F0E2',O+'3_Business_Builder_Habits_Letter.pdf','3_Business_Builder_Habits-01'),
'h':('Home & Family Binder','#3B3A36','#C96F4A','#F7F0E7',O+'4_Home_and_Family_Binder_Letter.pdf','4_Home_and_Family_Binder-01'),
'f':('Fit & Strong Tracker','#7A1F2B','#D9822F','#FAEEEA',None,'5_fit'),'m':('Money Mastery','#1B3F78','#D99A26','#EDF2FA',None,'6_money'),'s':('Study & Success','#44339A','#E0A02C','#F0EEFA',None,'7_study')}
def pg(k,n):
    f=f'/home/claude/pins/pg/{k}{n}'
    if not os.path.exists(f+'.png'): subprocess.run(['pdftoppm','-r','110','-png','-singlefile','-f',str(n),'-l',str(n),K[k][4],f])
    return f'file://{f}.png'
CSS='*{margin:0;box-sizing:border-box}body{width:1000px;height:1500px;font-family:Poppins;position:relative;overflow:hidden}img.b{position:absolute;border-radius:8px;box-shadow:0 14px 36px #0006}'
def foot(k,dark):
    n=html.escape(K[k][0]); c=K[k]
    return f'<div style="position:absolute;left:0;right:0;bottom:0;height:215px;background:{c[1] if not dark else c[2]};color:#fff"><img src="file:///tmp/c/{c[5]}.png" style="position:absolute;left:56px;bottom:34px;width:150px;border-radius:6px;box-shadow:0 8px 22px #0008"><div style="position:absolute;left:240px;top:52px"><div style="font-size:42px;font-weight:700;line-height:1.1">{n}</div><div style="font-size:27px;margin-top:10px">Part of the 7-planner bundle · Changing Habits</div></div></div>'
def H(p):
    t,k,_,ti,it,*_x=p; c=K[k]; T='<br>'.join(html.escape(x) for x in ti.split('|'))
    if t=='list':
        r=''.join(f'<div style="display:flex;align-items:center;gap:30px;background:#fff;border-radius:22px;height:132px;padding:0 34px;margin-bottom:20px;box-shadow:0 4px 14px #0001"><div style="flex:none;width:66px;height:66px;border-radius:50%;background:{c[2]};color:#fff;font-weight:700;font-size:34px;display:flex;align-items:center;justify-content:center">{i+1}</div><div style="font-size:38px;font-weight:500;line-height:1.18;color:#23262b">{html.escape(x)}</div></div>' for i,x in enumerate(it))
        return f'<body style="background:{c[3]}"><div style="background:{c[1]};height:445px;padding:0 60px;display:flex;align-items:center"><div style="font-size:98px;font-weight:700;line-height:1.08;color:#fff">{T}<div style="width:130px;height:10px;background:{c[2]};margin-top:30px;border-radius:5px"></div></div></div><div style="padding:36px 60px">{r}</div>{foot(k,False)}'
    if t=='page':
        a,b,d=[pg(k,n) for n in it]
        from PIL import Image
        def st(u,w,l,tp,rot):
            W,Hh=Image.open(u[7:]).size
            return f'<img class=b src="{u}" style="width:{w}px;left:{l}px;top:{tp}px;transform:rotate({rot}deg)">'
        return f'<body style="background:{c[3]}"><div style="padding:62px 60px 0;font-size:88px;font-weight:700;line-height:1.08;color:{c[1]}">{T}<div style="width:130px;height:10px;background:{c[2]};margin-top:26px;border-radius:5px"></div></div>{st(b,500,45,500,-5)}{st(d,500,455,500,5)}{st(a,570 if Image.open(a[7:]).size[0]<Image.open(a[7:]).size[1] else 860,215 if Image.open(a[7:]).size[0]<Image.open(a[7:]).size[1] else 70,470 if Image.open(a[7:]).size[0]<Image.open(a[7:]).size[1] else 600,0)}{foot(k,False)}'
    return f'<body style="background:{c[1]}"><div style="position:absolute;right:-160px;top:-160px;width:560px;height:560px;border-radius:50%;background:{c[2]};opacity:.22"></div><div style="position:absolute;left:-140px;bottom:120px;width:420px;height:420px;border-radius:50%;background:{c[2]};opacity:.14"></div><div style="position:absolute;left:70px;right:50px;top:0;bottom:215px;display:flex;align-items:center"><div style="font-size:100px;font-weight:700;line-height:1.18;color:#fff"><div style="width:130px;height:10px;background:{c[2]};margin-bottom:44px;border-radius:5px"></div>{T}</div></div>{foot(k,True)}'
os.makedirs('out',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport={'width':1000,'height':1500})
    for i,x in enumerate(P,1):
        open('/tmp/pin.html','w').write(f'<meta charset=utf8><style>{CSS}</style>'+H(x)); g.goto('file:///tmp/pin.html'); g.wait_for_timeout(150)
        o=g.evaluate("[...document.querySelectorAll('div')].filter(e=>e.scrollWidth>e.clientWidth+2&&e.clientWidth>0).length"); 
        g.screenshot(path=f'out/pin-{i:02d}.png')
        if o: print(i,'overflow',o)
