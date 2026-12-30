import re,json,html,unicodedata,hashlib,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ph import phonemize
V='aeiouöü'
ACC=dict(zip('aeiou','áéíóú'))
def finish(s):
    out=[]
    for w in s.split():
        n=len(re.findall('[aeiouöü]+',w.replace('ˈ','')))
        if n>1: w=re.sub("ˈ([^aeiouöü]*)([aeiou])",lambda m:m[1]+ACC[m[2]],w,count=1)
        w=w.replace('ˈ','')
        w=re.sub('g(?=[eiéí])','gu',w).replace('nggu','ngu')
        w=re.sub(r'([bdfgklmnprstvj])\1+',r'\1',w)
        out.append(w)
    return ' '.join(out)
def rep(s,m):
    for a,b in m:s=s.replace(a,b)
    return s
DE=[('ˌ',''),('ː',''),('̩',''),('̃','n'),('aɪ','ai'),('aʊ','au'),('ɔø','oi'),('ɔɪ','oi'),('tʃ','§'),('dʒ','y'),('ŋk','nk'),('ŋ','ng'),('ç','J'),('x','J'),('ʃ','sh'),('ʒ','sh'),('ɜ','er'),('ɐ','a'),('ə','e'),('ɪ','i'),('ʏ','ü'),('j','y'),('J','j'),('h','H'),('sH','sh'),('H','j'),('y','Y'),('ø','ö'),('œ','ö'),('ɔ','o'),('ʊ','u'),('ɑ','a'),('ɛ','e'),('ɾ','r'),('z','s'),('ɡ','g'),('§','ch'),('ʔ','')]
def de(ip):
    ip=re.sub(r'(?<=[aeiouɑɔɛɪʊʏøœyː])ɐ(?=[^\saeiou])','ɾ',ip).replace('ɒ','o').replace('ð','d').replace('ɹ','r').replace('θ','s').replace('æ','e').replace('ʌ','a').replace('w','u')
    # y (vocal) -> ü ; j (semivocal) -> y
    ip=ip.replace('yː','ü').replace('y','ü')
    s=rep(ip,DE).replace('Y','y')
    return finish(s)
EN=[('ɜːɹ','er'),('ɜː','er'),('ˌ',''),('ː',''),('̩','e'),('̃','n'),('ɔɪ','oi'),('aɪ','ai'),('aʊ','au'),('eɪ','ei'),('oʊ','ou'),('tʃ','§'),('dʒ','Y'),('ŋk','nk'),('ŋ','ng'),('h','H'),('ʃ','sh'),('ʒ','sh'),('j','Y'),('H','j'),('ð','d'),('θ','th'),('ɚ','er'),('ɜ','e'),('æ','a'),('ʌ','a'),('ɐ','a'),('ə','e'),('ᵻ','i'),('ɪ','i'),('ɛ','e'),('ɔ','o'),('ɑ','a'),('ʊ','u'),('ɹ','r'),('ɾ','d'),('z','s'),('ɡ','g'),('§','ch'),('Y','y'),('ʔ','')]
def en(ip):
    ip=ip.replace('ɒ','o')
    ip=re.sub(r'dʒ(?![aeiouæɑɔəɚɛɜɪʊʌɐᵻ])','tʃ',ip)
    return finish(rep(ip,EN))
CHO={'aktion':'aktsión','termin':'termín','salat':'salát','aprikose':'aprikóse','spital':'shpitál','mineral':'minerál','oktober':'október','septämber':'septémber','dezämber':'detsémber','autobahnvignette':'áutoban-viñéte','quittig':'kvítig','auguscht':'ogúsht','graduus':'gradús','familie':'famílie','wie':'vi','sie':'si','adrässe':'adrése','parkiere':'parkiére','kollege':'kolégue','exgüsi':'exgüsi','merci':'mérsi','trottoir':'trótuar','perron':'pérron','billett':'biliét','velo':'félo','portemonnaie':'pórtmone','glace':'glásse','poulet':'púle','retour':'retúr','vis-à-vis':'visaví','dessert':'désser','crème':'krem','chef':'shef','pommes':'pom','frites':'frit','handy':'jéndi','t-shirt':'tíshert','wlan-passwort':'vélan-pásvort','wc':'vetsé','u-bahn':'ú-ban','sim-charte':'sim-járte','restaurant':'restorán','ihne':'íne','ihri':'íri','ihres':'íres','omelette':'ómlet','zucchetti':'tsukéti','joghurt':'yógurt','jagge':'yáke','orangesaft':'oránshesaft','orange':'oránshe','service':'sérvis','vegetarier':'vegetárier','vegetarierin':'vegetárierin','november':'novémber','novämber':'novémber','serviette':'serviéte','batterie':'baterí','apothek':'apoték','museum':'muséum','toilette':'tualéte','reservation':'reservatsión','reserviert':'reserviért','fotografiere':'fotografíere','funktioniert':'funktsioniért','kei':'kei','stress':'shtres','zentrum':'tséntrum','kiosk':'kíosk','banane':'banáne','tomate':'tomáte','natel':'natél','august':'ogósht','hotel':'jotél','croissant':'kruasán','laktosefrei':'laktósefrei','alkoholfrei':'alkojólfrei','separat':'separát','allergisch':'alérguish','medikamänt':'medikamént','polizei':'politséi','polizeiposchte':'politséi-poshte','bäckerei':'bekerei','ambulanz':'ambulánts','diabetiker':'diabétiker','diabetikerin':'diabétikerin','konsulat':'konsulát','formular':'formulár','telefon':'télefon','telefonnummere':'télefon-númere','kilo':'kílo','aubergine':'obershín','april':'aprílʼ'.replace('ʼ',''),'juni':'yúni','juli':'yúli','januar':'yánuar','minibar':'minibar','creme':'krem','sunnecreme':'súnekrem','rezept':'retsépt','moment':'momént','momänt':'momént','dolmetscher':'dólmecher','peperoni':'peperóni','kafi':'káfi','problem':'problém','spanie':'shpánie','taxi':'táksi','kasse':'káse','tourismusbüro':'turísmus-büro','identitätscharte':'identitéts-járte','bancomat':'bankomát','ladegrät':'ládegret','tram':'tram'}
def chw(w):
    lw=w.lower()
    if lw in CHO:return CHO[lw]
    s=lw
    s=s.replace('tsch','Q').replace('sch','S')
    s=re.sub('^s([tp])',r'S\1',s)
    s=re.sub('chs','ks',s).replace('ck','k').replace('ch','X').replace('qu','kv').replace('ph','f')
    s=s.replace('tz','Z').replace('zz','Z').replace('z','Z').replace('x','ks')
    s=re.sub('(?<=[aeiouäöü])h(?![aeiouäöü])','',s)
    s=s.replace('h','X')
    s=s.replace('eu','oi').replace('äu','oi').replace('ä','e')
    s=re.sub(r'([aeouöüi])\1',r'\1',s)
    s=s.replace('v','f').replace('w','v').replace('j','y')
    s=re.sub(r'([bdfgklmnprst])\1',r'\1',s)
    s=s.replace('gue','g#e')
    s=re.sub('g(?=[ei])','gu',s)
    # acento: primera sílaba salvo prefijos átonos
    if len(re.findall('[aeiouöü]+',s))>1:
        m=re.match(r'(fer|be|er|ent)(?=[^aeiouöü]*[aeiouöü])',s)
        k=m.end() if m and lw.startswith(('ver','be','er','ent')) and lw not in('beeri','besser','bett') and not (m[0]=='be' and lw.startswith('bee')) else 0
        rest=s[k:]
        if '#' in rest: rest=''
        mm=re.search('(?<!g)[aeiouöü]|(?<=g)[aoöüei]|(?<=g)u(?![ei])',rest)
        if mm:
            i=mm.start()
            rest=rest[:i]+ACC.get(rest[i],rest[i])+rest[i+1:]
        s=s[:k]+rest if rest else s
    s=s.replace('g#e','gúe').replace('gué#','gú')
    return s.replace('Q','ch').replace('S','sh').replace('X','j').replace('Z','ts')
def ch(t):
    t=re.sub(r"[?!.,()…]",' ',t).replace("'",'')
    return ' '.join(chw(w) for w in t.split())
OV={'das Joghurt':'das yógurt','der Joghurt':'der yógurt','die Orange':'di oránshe','gluten-free':'glúten-fri','das T-Shirt':'das tíshert','Servus':'sérvus','Baba':'babá','Bankomat':'bánkomat'}
cats=[];rows=[]
for l in open('data.txt',encoding='utf8'):
    l=l.strip()
    if l.startswith('## '):
        ico,name=l[3:].split(' ',1);cats.append((ico,name));continue
    m=re.match(r'(.*?)(?:#([^#|]*))?$',l);p=m[1].split('|')
    same=p[2] in('=',p[1]);p[2]=p[1] if same else p[2]
    rows.append(dict(c=len(cats)-1,es=p[0],de=p[1],at=p[2],ch=p[3],en=p[4],k=m[2] or '',same=same))
clean=lambda t:t.replace('...',' ').replace('WLAN-Passwort','Welan-Passwort').replace("G'spritzte",'Gspritzte')
def run(key,lang):
    r=phonemize([clean(x[key]) for x in rows],language=lang,with_stress=True)
    assert len(r)==len(rows);return r
for x,a,b,c in zip(rows,run('de','de'),run('at','de'),run('en','en-us')):
    f=lambda s:re.sub(r'\([a-z-]+\)','',s)
    x['pd']=OV.get(x['de'],de(f(a)));x['pa']=OV.get(x['at'],de(f(b)));x['pe']=OV.get(x['en'],en(f(c)));x['pc']=ch(x['ch'])
json.dump(dict(cats=cats,rows=rows),open('data.json','w'),ensure_ascii=False)
if __name__=='__main__':
    left=set(''.join(x[k] for x in rows for k in('pd','pa','pe','pc')))
    print(''.join(sorted(left)))
    for x in []:print(x['de'],'→',x['pd'],'|',x['ch'],'→',x['pc'],'|',x['en'],'→',x['pe'])
