import cv2,numpy as np,subprocess
v=np.load('v.npy'); n,H,W,_=v.shape; ref=v[0]
gray=lambda x:cv2.GaussianBlur(cv2.cvtColor(x,cv2.COLOR_RGB2GRAY),(3,3),0)
g0=gray(ref)
# track paper: top rows, title lines, pins, bottom edge; not the changing squares
am=np.zeros((H,W),np.uint8); cv2.fillPoly(am,[np.array([[24,128],[284,195],[284,356],[24,322]])],255); cv2.fillPoly(am,[np.array([[24,592],[284,586],[284,690],[24,712]])],255)
am[320:600,24:44]=255; am[350:590,268:284]=255
pm=np.zeros((H,W),np.float32); cv2.fillPoly(pm,[np.array([[37,337],[276,369],[277,586],[40,594]],np.int32)],1); pm=cv2.GaussianBlur(pm,(7,7),0)
out=v.copy(); M=np.eye(3,dtype=np.float32); cs=[]
yy,xx=np.mgrid[0:H,0:W]
X0,Y0,X1,Y1=0,100,330,740
Hs={}; Mc=np.eye(3,dtype=np.float32)
for t in list(range(0,n,8))+[n-1]:
    cc,Mc=cv2.findTransformECC(g0[Y0:Y1,X0:X1].copy(),gray(v[t])[Y0:Y1,X0:X1].copy(),Mc,cv2.MOTION_HOMOGRAPHY,(3,60,1e-5),am[Y0:Y1,X0:X1].copy(),3); cs.append(round(float(cc),3)); Hs[t]=Mc.copy()
T=np.float32([[1,0,X0],[0,1,Y0],[0,0,1]]); Ti=np.linalg.inv(T); ks=sorted(Hs)
for t in range(n):
    M=np.stack([[np.interp(t,ks,[Hs[k][i,j] for k in ks]) for j in range(3)] for i in range(3)]).astype(np.float64); M=T@M@Ti
    w=cv2.warpPerspective(ref,M,(W,H),flags=cv2.INTER_LANCZOS4).astype(np.float32); m=cv2.warpPerspective(pm,M,(W,H))
    # light: low-frequency ratio from unchanged paper around the patch
    ok=((cv2.warpPerspective(am,M,(W,H))>128)).astype(np.float32)[100:740,0:330]
    a=v[t][100:740,0:330].astype(np.float32); b=w[100:740,0:330]
    B=lambda x:cv2.resize(cv2.GaussianBlur(cv2.resize(x,(83,160),interpolation=cv2.INTER_AREA),(0,0),10),(330,640))
    r=(B(a*np.repeat(ok[...,None],3,2))+1e-3)/(B(b*np.repeat(ok[...,None],3,2))+1e-3); r=np.clip(r,.93,1.07)
    w[100:740,0:330]*=r
    out[t]=np.clip(v[t]*(1-m[...,None])+w*m[...,None],0,255).astype(np.uint8)
print(cs[::20],min(cs))
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 720x1280 -r 24 -i - -i cal3_20261231_s2.mp4 -map 0:v -map 1:a -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p -c:a copy s2fix.mp4',shell=True,stdin=subprocess.PIPE)
p.stdin.write(out.tobytes()); p.stdin.close(); p.wait()
cv2.imwrite('c.png',cv2.cvtColor(np.hstack([out[i][100:720,0:330] for i in (4,40,80,130,180)]),cv2.COLOR_RGB2BGR))
