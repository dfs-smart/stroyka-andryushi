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
for k,f in {'голос мамы':'mama','дорожная фреза':'mama-mill','асфальтоукладчик':'mama-paver'}.items(): # записи мамы звучат вместо диктора
    b=(Path(__file__).parent/(f+'.mp3')).read_bytes();at[k]=[len(data),len(b)];data+=b
j=json.dumps(at,ensure_ascii=False,separators=(',',':')).encode()
Path(out).write_bytes(struct.pack('<I',len(j))+j+data)
print(len(at),'фраз',len(seen),'записей',round((4+len(j)+len(data))/1e6,2),'МБ; без записи:',miss)
if len(sys.argv)>4:
    s=open(game,encoding='utf-8').read();assert s.count('<script>')==1
    s=re.sub(r'<link rel="manifest"[^>]*>\n','',s)
    mime={'.png':'image/png','.webp':'image/webp'}
    s=re.sub(r'foto/[\w-]+(\.png|\.webp)',lambda m:'data:'+mime[m[1]]+';base64,'+base64.b64encode((Path(game).parent/m[0]).read_bytes()).decode(),s)   # фото тоже внутрь файла
    open(sys.argv[4],'w',encoding='utf-8',newline='\n').write(s.replace('<script>','<script type="text/plain" id="voice-pack">'+base64.b64encode(Path(out).read_bytes()).decode()+'</script>\n<script>'))
