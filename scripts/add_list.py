# 새 곡 목록(장르|세부|제목|가수[|N])을 songs.txt에 중복 없이 추가
import sys, re, json, unicodedata
def norm(s):
    s = unicodedata.normalize('NFKC', s).lower()
    return re.sub(r'[^0-9a-z가-힣぀-ヿ一-鿿]', '', s)
def tkeys(t):
    ks = {norm(t)}; b = t
    while re.search(r'\([^()]*\)', b): b = re.sub(r'\([^()]*\)', '', b)
    ks.add(norm(b)); ks |= {norm(x) for x in re.findall(r'\(([^()]*)\)', t)}
    return {k for k in ks if len(k) >= 2}
alias = json.loads(re.search(r'const ALIAS=(\{.*?\});', open('scripts/template.html', encoding='utf-8').read()).group(1))
EXTRA = {'빅뱅': 'bigbang', '방탄소년단': 'bts', '엑소': 'exo', '샤이니': 'shinee', '세븐틴': 'seventeen', '소녀시대': 'snsd', '아이유': 'iu', '태연': 'taeyeon', '태양': 'taeyang', 'TWICE': '트와이스', 'Red Velvet': '레드벨벳', 'BLACKPINK': '블랙핑크', 'G-DRAGON': '지드래곤', '2NE1': '투애니원', 'WINNER': '위너', 'iKON': '아이콘'}
def atoks(a):
    a2 = re.split(r'(?i)\bfeat\.?|\(feat|\(prod', a)[0]
    toks = {norm(p) for p in re.split(r'[()\[\],&/×·]| X ', a2)} | {norm(a2)}
    for k, v in list(alias.items()) + list(EXTRA.items()):
        if k.lower() in a.lower(): toks |= {norm(x) for x in v.split()} | {norm(k)}
    return {t for t in toks if len(t) >= 2}
p = 'songs.txt'
L = [l.rstrip('\n').split('|') for l in open(p, encoding='utf-8') if l.strip()]
idx = {}
for f in L:
    for k in tkeys(f[2]): idx.setdefault(k, []).append(f)
add = 0; dup = []
for l in open(sys.argv[1], encoding='utf-8'):
    if not l.strip(): continue
    f = l.rstrip('\n').split('|'); assert len(f) in (4, 5), f
    at = atoks(f[3]); hit = None
    for k in tkeys(f[2]):
        for m in idx.get(k, []):
            if atoks(m[3]) & at: hit = m; break
        if hit: break
    if hit:
        dup.append(f[2] + '/' + f[3] + ' = ' + hit[2] + '/' + hit[3])
        if len(f) == 5 and f[4] == 'N':
            while len(hit) < 5: hit.append('')
            hit[4] = 'N'
        continue
    L.append(f); add += 1
    for k in tkeys(f[2]): idx.setdefault(k, []).append(f)
open(p, 'w', encoding='utf-8').write('\n'.join('|'.join(x).rstrip('|') for x in L) + '\n')
print('추가', add, '이미 있음', len(dup)); print('\n'.join(dup))
