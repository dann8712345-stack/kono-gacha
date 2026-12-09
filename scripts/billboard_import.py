# 빌보드 Hot 100 기록(TidyTuesday 2021-09-14)과 스포티파이 음원 특성으로 팝송/해외 힙합/해외 R&B를 고르고 분위기를 정한다
# 사용법: python3 scripts/billboard_import.py 추가목록.txt mood_auto.txt
import csv,collections,ast,re,sys
import os
# rfordatascience/tidytuesday 저장소의 data/2021/2021-09-14 폴더 경로
D=os.environ.get('BILLBOARD_DIR','tidytuesday/data/2021/2021-09-14/')
af={r['song_id']:r for r in csv.DictReader(open(D+'audio_features.csv',encoding='utf-8'))}
bb={}
for r in csv.DictReader(open(D+'billboard.csv',encoding='utf-8')):
    sid=r['song_id']; y=int(r['week_id'].split('/')[-1]); p=int(r['peak_position'])
    b=bb.setdefault(sid,{'song':r['song'],'perf':r['performer'],'y':y,'peak':p,'wk':0})
    b['y']=min(b['y'],y); b['peak']=min(b['peak'],p); b['wk']=max(b['wk'],int(r['weeks_on_chart']))
XMAS=re.compile(r"christmas|santa|jingle|xmas|sleigh|rudolph|snow(man)?\b|mistletoe|let it snow|feliz navidad",re.I)
out=[];st=collections.Counter()
def f(x):
    try: return float(x)
    except: return None
for sid,b in bb.items():
    y,p,wk=b['y'],b['peak'],b['wk']
    if not ((y>=1975 and p<=40) or (y>=2000 and wk>=12)): continue
    a=af.get(sid)
    try: G=ast.literal_eval(a['spotify_genre']) if a else []
    except: G=[]
    gs=" | ".join(G).lower()
    if not G: st['nogenre']+=1; continue
    if re.search(r"latin|reggaeton|mexican|banda|corrido|norteno|tropical|cumbia|bachata|salsa|k-pop|j-pop|spanish",gs): st['latin/asia']+=1; continue
    if 'country' in gs and not re.search(r'\bpop\b|dance pop',gs): st['country']+=1; continue
    if re.search(r'children|novelty|comedy|show tunes|broadway|polka|gospel|worship|christian',gs) and not re.search(r'\bpop\b',gs): st['misc']+=1; continue
    t=b['song']; pf=re.sub(r'\s+(Featuring|featuring|Feat\.|feat\.|With|with|x|X)\s+',' & ',b['perf'])
    if re.search(r'[^\x00-\x7f’‘“”é…–—]',t): st['nonascii']+=1; continue
    E,V,Dn=f(a.get('energy')),f(a.get('valence')),f(a.get('danceability'))
    up=None if E is None else (E>=0.62 and ((V or 0)>=0.4 or (Dn or 0)>=0.62))
    if XMAS.search(t): c,s='팝송','캐롤'; m='U' if up else 'C'
    elif any(('hip hop' in x or x in ('rap','trap','drill','crunk','hyphy','g funk','grime','gangster rap','dirty south rap','southern hip hop','melodic rap','emo rap','trap queen','miami bass') or (x.endswith(' rap') and x!='pop rap')) for x in (z.lower() for z in G)): c,s='힙합','해외 힙합'; m='U' if (E or 0)>=0.55 else 'C'
    elif re.search(r'r&b|soul|funk|quiet storm|new jack|urban contemporary|motown|disco',gs): c,s='R&B','해외 R&B'; m='U' if up else 'C'
    else: c,s=('팝송','신나는 팝') if up else ('팝송','감성 팝'); m='U' if up else 'C'
    if E is None: m=''
    st[c]+=1
    out.append((c,s,t,pf,m,y))
print(st)
with open(sys.argv[1],'w',encoding='utf-8') as fo:
    for c,s,t,pf,m,y in out: fo.write(f"{c}|{s}|{t}|{pf}\n")
with open(sys.argv[2],'w',encoding='utf-8') as fo:
    for c,s,t,pf,m,y in out:
        if m: fo.write(f"{m}|{t}|{pf}\n")
