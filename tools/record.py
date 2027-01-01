import sys,re,os,torch,lameenc;sys.path.insert(0,sys.argv[3])
from phrases import *
P,D,N=phrases(sys.argv[2]);out=sys.argv[4];i,n=int(sys.argv[5]),int(sys.argv[6])
T=sorted({spoken(p,D) for p in P if 'телефон' not in p and 'Послушайте' not in p and 'Русский голос' not in p})
torch.set_num_threads(1)
m=torch.package.PackageImporter(sys.argv[1]).load_pickle('tts_models','model')
import hashlib
for t in T[i::n]:
    f=os.path.join(out,hashlib.md5(t.encode()).hexdigest()+'.mp3')
    if os.path.exists(f): continue
    a=m.apply_tts(text=t,speaker='baya',sample_rate=24000)
    k=(a.abs()>.01).nonzero().flatten(); assert len(k)>2000,t
    a=a[max(0,int(k[0])-700):int(k[-1])+1800]
    w=a.unfold(0,1200,600).pow(2).mean(1).sqrt();loud=w[w>w.max()*.25].mean();a=(a*min(.13/loud,.97/a.abs().max()))
    e=lameenc.Encoder();e.set_bit_rate(40);e.set_in_sample_rate(24000);e.set_channels(1);e.set_quality(2);e.silence()
    d=bytes(e.encode(bytes((a*32767).short().untyped_storage()))+e.flush())
    open(f+'.t','wb').write(d);os.replace(f+'.t',f)
print('готово',i,len(T))
