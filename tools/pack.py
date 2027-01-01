# Собирает voice.bin из записанных фраз и, если просят, один файл для игры без интернета
import sys,os,re,json,struct,hashlib,base64
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from phrases import *
game,clips,out=sys.argv[1:4]
P,D,N=phrases(game);at={};data=b'';seen={};miss=[]
for p in P:
    t=spoken(p,D);h=hashlib.md5(t.encode()).hexdigest();f=Path(clips)/(h+'.mp3')
    if not f.exists(): miss.append(p);continue
    if h not in seen: b=f.read_bytes();seen[h]=[len(data),len(b)];data+=b
    at[re.sub(r'\.$','',re.sub('[«»]','',p)).lower()]=seen[h]
j=json.dumps(at,ensure_ascii=False,separators=(',',':')).encode()
Path(out).write_bytes(struct.pack('<I',len(j))+j+data)
print(len(at),'фраз',len(seen),'записей',round((4+len(j)+len(data))/1e6,2),'МБ; без записи:',miss)
if len(sys.argv)>4:
    s=open(game,encoding='utf-8').read();assert s.count('<script>')==1
    open(sys.argv[4],'w',encoding='utf-8',newline='\n').write(s.replace('<script>','<script type="text/plain" id="voice-pack">'+base64.b64encode(Path(out).read_bytes()).decode()+'</script>\n<script>'))
