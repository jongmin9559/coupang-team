import sys, torch, numpy as np
from PIL import Image
from spandrel import ModelLoader
torch.set_num_threads(8)
m = ModelLoader().load_from_file('/tmp/tw/sr/RealESRGAN_x4plus.pth').model.eval()
T=200; P=16
for f in sys.argv[1:]:
    im=np.asarray(Image.open(f'/tmp/tw/{f}.jpg').convert('RGB')).astype(np.float32)/255
    H,W,_=im.shape; out=np.zeros((H*4,W*4,3),np.float32)
    for y in range(0,H,T):
        for x in range(0,W,T):
            y0,x0=max(y-P,0),max(x-P,0); y1,x1=min(y+T+P,H),min(x+T+P,W)
            t=torch.from_numpy(im[y0:y1,x0:x1].transpose(2,0,1))[None]
            with torch.no_grad(): o=m(t)[0].numpy().transpose(1,2,0)
            yy,xx=(y-y0)*4,(x-x0)*4; h=min(T,H-y)*4; w=min(T,W-x)*4
            out[y*4:y*4+h,x*4:x*4+w]=o[yy:yy+h,xx:xx+w]
    o=Image.fromarray((np.clip(out,0,1)*255).round().astype(np.uint8))
    o.resize((W*2,H*2),Image.LANCZOS).save(f'/tmp/tw/hi/{f}.png'); print('done',f,flush=True)
