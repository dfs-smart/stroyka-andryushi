# Полный список фраз, которые произносит игра: готовые строки и все сочетания из шаблонов
import re
def phrases(path):
    s=open(path,encoding='utf-8').read();js=s[s.index('<script>'):]
    js=re.sub(r'const STRESS=Object.fromEntries\(`.*?`','',js,flags=re.S);js=re.sub(r'(?m)(^|\s)//.*$','',js);js=re.sub(r'/\*.*?\*/','',js,flags=re.S)
    block=lambda a,b='\n\n|;\n':re.split(b,js[js.index(a):],maxsplit=1)[0]
    q=lambda t:re.findall(r"'((?:[^'\\]|\\.)*)'",t)
    names=re.findall(r"name:'([^']*)',(?:short|horn)",block('const CAR={'))
    signs=re.findall(r"name:'([^']*)',ask",block('const SIGNS={','const BINS')); 
    bins=re.findall(r"name:'([^']*)',c:'[^']*',x:\d+,ask:'([^']*)',to:'([^']*)'",js)
    items=re.findall(r"\['\w+','([^']*)','(\w+)'\]",block('const ITEMS=')); what=dict(re.findall(r"(\w+):'([^']*)'",block('const WHAT=')))
    to=dict(zip(['paper','plastic','glass','mixed'],[b[2] for b in bins]))
    autos=re.findall(r"\['#\w+','([А-Я][^']*)'\]",block('const AUTOS=')); nums=['один','два','три','четыре','пять']
    parts=[x for x in re.findall(r"\['\w+','([А-Я][^']*)',\[",block('const ON_FRAME=','const ODD'))]+re.findall(r"\['\w+','\w+','([А-Я][^']*)'",block('const ODD='))
    N=set(names+signs+parts+[b[0] for b in bins]+[i[0] for i in items])
    N|={c+' краска' for _,c in re.findall(r"\['(#\w+)','([а-яё]+)'\]",block('const PALETTE='))}|{'номер %d'%i for i in range(1,10)}|{'без номера'}
    N|={x for x in q(block('const STICKERS=')) if re.match('[А-Я]',x)}|{c+' мигалка' for c in re.findall(r"'([а-яё]+)'\]",block('const BEACONS='))}
    N|=set(re.findall(r"\[\d,'([^']*гирлянд[^']*)'\]",js))
    P=set()
    def add(t): P.update(x.strip() for x in re.findall(r'[^.!?]+[.!?]*',t))
    for m in re.finditer(r"'((?:[^'\\\n]|\\.)*)'",js):
        if js[max(0,m.start()-5):m.start()].endswith('note('): continue
        for x in re.findall(r'[^.!?]+[.!?]+',m[1]):
            x=x.strip()
            if re.match('[А-ЯЁ]',x) and len(re.findall('[а-яё]',x))>1: P.add(x)
    for n in names:
        fem=n[-1]=='а'
        for t in ['%s едет!','%s.','%s: моя работа уже сделана!','%s: моя работа будет чуть позже.','%s сейчас не '+('нужна.' if fem else 'нужен.'),'%s: ржавчины нет, всё в порядке!']: add(t%n)
    for n in signs: add('Это знак «%s».'%n);add('Знак «%s».'%n)
    for n,a,t in bins: add('Этот мусоровоз приехал %s.'%a);add('А мусоровоз приехал %s!'%a);add('Тут %s.'%n.lower());add(n+'!');add('Ищи %s бак!'%t)
    for n,b in items: add('%s: %s.'%(n,what[b]))
    for c in autos: add(c+' машина.')
    for n in nums: add('Её место номер %s.'%n);add('Это место номер %s.'%n);add('А нужно место номер %s!'%n)
    for i in range(1,9): add('Собрано машин: %d из 9.'%i)
    for w in re.findall(r"what:'([^']*)'",js): add('Мы строим %s.'%w)
    for w in re.findall(r"'(Подцепи крюком [^']*)'",js): add(w+' и поставь на светлое место!')
    return sorted(P|N), {w.lower():re.search('[А-Я]',w).start() for w in re.search(r'const STRESS=Object.fromEntries\(`(.*?)`',s,re.S)[1].split()}, N
NUM=['','один','два','три','четыре','пять','шесть','семь','восемь','девять']
def spoken(t,D):
    t=t.replace('из 9','из девяти');t=re.sub(r'\d',lambda m:NUM[int(m[0])],t).replace('«','').replace('»','')
    if t[-1] not in '.!?': t+='.'
    t=t[0].upper()+t[1:]
    return re.sub('[а-яёА-ЯЁ]+',lambda m:m[0] if D.get(m[0].lower()) is None else m[0][:D[m[0].lower()]]+'+'+m[0][D[m[0].lower()]:],t)
