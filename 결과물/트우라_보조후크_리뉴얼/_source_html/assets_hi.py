from PIL import Image
import numpy as np, sys
from scipy import ndimage
from rembg import remove, new_session
W='/tmp/tw/'; O=W+'ah/'
def X(b): return tuple(v*2 for v in b)
which=sys.argv[1:]
if 's04' in which:
    s=new_session('isnet-general-use')
    cut=remove(Image.open(W+'hi/s04.png').convert('RGB'),session=s).convert('RGBA')
    a=np.array(cut); al=a[...,3].astype(float); a[...,3]=np.clip((al-40)*2.2,0,255).astype(np.uint8)
    a[:584,:,3]=0; a[584:880,:524,3]=0
    def clean(a):
        m=a[...,3]>20; lab,k=ndimage.label(m); sz=ndimage.sum(m,lab,range(1,k+1))
        keep=np.isin(lab,[i+1 for i,v in enumerate(sz) if v>8000]); a=a.copy(); a[...,3]=np.where(keep,a[...,3],0)
        im=Image.fromarray(a); return im.crop(im.getbbox())
    clean(a).save(O+'pair.png')
    r=a.copy(); r[:,:1070,3]=0; clean(r).save(O+'single.png')
    l=a.copy(); l[:,1080:,3]=0; clean(l).save(O+'single_l.png')
if 's03' in which:
    Image.open(W+'hi/s03.png').crop(X((305,420,700,895))).save(O+'man.jpg',quality=97)
if 's08' in which:
    s8=Image.open(W+'hi/s08.png')
    for i,b in enumerate([(20,355,310,635),(355,355,650,635),(690,355,985,635)],1): s8.crop(X(b)).save(O+f'step{i}.jpg',quality=97)
if 's05' in which:
    s5=Image.open(W+'hi/s05.png')
    for n,(x0,x1) in zip(['ex_pull','ex_dead','ex_row','ex_lat'],[(30,270),(330,525),(570,765),(805,995)]):
        s5.crop(X((x0,380,x1,670))).save(O+n+'.jpg',quality=97)
print('ok',which)
