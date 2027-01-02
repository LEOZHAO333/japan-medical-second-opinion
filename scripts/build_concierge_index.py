"""Build api/_concierge-drugs.json (AI 咨询管家药品别名索引) from scripts/hubs/drug_pages.json.
Run after build_chronic.py. --check fails if the committed file is stale."""
import json,re,collections,sys,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d=json.load(open(os.path.join(ROOT,'scripts/hubs/drug_pages.json'),encoding='utf-8'))
FORM=r'(OD錠|錠|カプセル|点眼液|点鼻液|顆粒|細粒|ドライシロップ|シロップ|注射液|注射用|静注用|静注|筋注用|筋注|皮下注|注射|注|軟膏|クリーム|ローション|テープ|パップ|坐剤|吸入|内用液|散|ゲル|外用液|配合|小児用|\d).*$'
SALT={'hydrochloride','sodium','hydrate','sulfate','calcium','potassium','mesylate','mesilate','tosilate','tosylate','maleate','fumarate','besilate','besylate','acetate','citrate','tartrate','succinate','hydrobromide','dihydrochloride','monohydrate','magnesium','phosphate','bromide','nitrate','chloride','(oral)','(obesity)','(injection)'}
STOP={'human','vitamin','iron','recombinant','dried','purified','compound','freeze-dried','alpha','beta','elemental','concentrated','insulin','placental','placenta'}
EXTRA={'/guide/411/':['弥可保','甲钴胺注射液'], '/medicines/054/':['Mounjaro','Zepbound','穆峰达'],'/guide/105/':['美斯曼','Melsmon']}
HIGH={'/guide/063/':'纳呋拉啡','/guide/105/':'美思满','/guide/095/':'地西泮栓'}
items=[];alias=collections.defaultdict(set)
for u,v in d.items():
    names=set()
    for j in re.split(r'[／/・]',v['jp']):
        j=j.strip(); 
        if len(j)>=2: names.add(j)
        b=re.sub(FORM,'',j).strip()
        if len(b)>=3: names.add(b)
    if v['cn'] and v['cn']!='—':
        for c in re.split(r'[（）()、／/，,]',v['cn']):
            c=c.strip()
            if len(c)>=2: names.add(c)
    en=v['en'].strip(); names.add(en.lower())
    toks=[t for t in re.split(r'\s+',en.lower()) if t not in SALT]
    if toks:
        names.add(' '.join(toks))
        if toks[0] not in STOP and len(toks[0])>=5 and not toks[0].startswith('('): names.add(toks[0])
    for x in EXTRA.get(u,[]): names.add(x)
    names={n for n in names if not re.fullmatch(r'[\d\s.%/]+',n) and n not in ('暂译','/')}
    for n in names: alias[n.lower()].add(u)
    items.append({'u':u,'jp':v['jp'],'en':en,'cn':v['cn'],'use':v['use'],'area':v['area'],'n':sorted(names,key=lambda n:(-len(n),n))})
out=json.dumps({'items':items,'high':HIGH},ensure_ascii=False,separators=(',',':'))+'\n'
p=os.path.join(ROOT,'api/_concierge-drugs.json')
if '--check' in sys.argv:
    cur=open(p,encoding='utf-8').read() if os.path.exists(p) else ''
    assert cur==out,'api/_concierge-drugs.json is stale: run python3 scripts/build_concierge_index.py'
    assert len(items)==len(d) and all(os.path.exists(os.path.join(ROOT,x['u'].strip('/'),'index.html')) for x in items),'drug page missing'
    print(f'PASS: concierge drug index up to date — {len(items)} drugs, {sum(len(x["n"]) for x in items)} aliases, high-risk {len(HIGH)}')
else:
    open(p,'w',encoding='utf-8').write(out); print('wrote',p,len(items))
