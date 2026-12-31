"""Make a 360p clip from Google clear: python3 sharpen.py in.mp4 out.mp4 [sec_from sec_to]   -> 1080x1920, sound kept.
Needs torch (pip) and MODEL=realesr-animevideov3.pth or realesr-general-x4v3.pth from github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0"""
import sys,os,subprocess,time,numpy as np,torch
from torch import nn
import torch.nn.functional as Fn
torch.set_num_threads(os.cpu_count()); M=os.environ.get('MODEL','realesr-animevideov3.pth')
sd=torch.load(M,map_location='cpu',weights_only=True); sd=sd.get('params',sd.get('params_ema',sd))
n=max(int(k.split('.')[1]) for k in sd); L=[]
for i in range(n+1):
    w=sd[f'body.{i}.weight']
    L.append(nn.PReLU(len(w)) if w.dim()==1 else nn.Conv2d(w.shape[1],w.shape[0],3,1,1))
net=nn.Module(); net.body=nn.ModuleList(L); net.load_state_dict(sd); net.eval().to(memory_format=torch.channels_last)
f,o=sys.argv[1:3]; cut=['-ss',sys.argv[3],'-t',str(float(sys.argv[4])-float(sys.argv[3]))] if len(sys.argv)>4 else []
W,H,R=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,r_frame_rate','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().split(',')[:3]; W,H=int(W),int(H)
r=subprocess.Popen(['ffmpeg','-v','error',*cut,'-i',f,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',R,'-i','-',*cut,'-i',f,'-map','0:v','-map','1:a?','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',o],stdin=subprocess.PIPE)
t=time.time(); k=0
with torch.inference_mode():
    while len(b:=r.stdout.read(W*H*3))==W*H*3:
        x=torch.from_numpy(np.frombuffer(b,np.uint8).reshape(1,H,W,3).copy()).permute(0,3,1,2).float().div(255).contiguous(memory_format=torch.channels_last); y=x
        for m in net.body: y=m(y)
        y=Fn.pixel_shuffle(y,4)+Fn.interpolate(x,scale_factor=4,mode='nearest')
        y=Fn.interpolate(y,size=(1920,1080),mode='area').clamp(0,1).mul(255).round().byte()[0].permute(1,2,0).contiguous().numpy()
        w.stdin.write(y.tobytes()); k+=1
w.stdin.close(); w.wait(); print(k,'frames',round((time.time()-t)/max(k,1),2),'s each')
