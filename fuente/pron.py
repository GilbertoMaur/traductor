# diccionario de pronunciación: 80k palabras alemanas, 45k inglesas
import json,sys,re
from multiprocessing import Pool
sys.argv=['x']
import build as B
from ph import phonemize
from wordfreq import top_n_list
def job(a):
    lang,ws=a
    r=phonemize(ws,language=lang,with_stress=True)
    f=B.de if lang=='de' else B.en
    return [(w,f(re.sub(r'\([a-z-]+\)','',x))) for w,x in zip(ws,r)]
if __name__=='__main__':
    for lang,n,o in(('de',80000,'pd'),('en-us',45000,'pe')):
        ws=[w for w in top_n_list(lang[:2],n) if re.fullmatch(r"[a-zäöüß'éè-]+",w)]
        ch=[(lang,ws[i:i+2500]) for i in range(0,len(ws),2500)]
        with Pool(8) as p:res=[y for x in p.map(job,ch) for y in x]
        res=[(w,p) for w,p in res if p]
        open(o+'.txt','w').write('\n'.join(w+'\t'+p for w,p in res));print(o,len(res),res[500:510])
