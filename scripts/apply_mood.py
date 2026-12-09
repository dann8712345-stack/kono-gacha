# songs.txt 9번째 칸(분위기: U/C/빈칸)을 채운다. 우선순위: 기본값 < mood_auto.txt(차트 음원 수치) < mood.txt(수동)
import collections, os
DEF_U = {('팝송','신나는 팝'),('힙합','해외 힙합'),('힙합','신나는 힙합'),('힙합','붐뱁'),('팝송','캐롤')}
DEF_C = {('팝송','감성 팝'),('힙합','싱잉랩'),('R&B','국내 R&B'),('R&B','해외 R&B')}
def load(fn):
    ov = []
    if not os.path.exists(fn): return ov
    for l in open(fn, encoding='utf-8'):
        if not l.strip() or l.startswith('#'): continue
        m, t, a = l.rstrip('\n').split('|', 2)
        ov.append((m, t, a))
    return ov
auto, man = load('data/mood_auto.txt'), load('data/mood.txt')
def idx(ov):
    d = collections.defaultdict(list)
    for i, (m, t, a) in enumerate(ov): d[t].append((i, m, a))
    return d
ia, im = idx(auto), idx(man)
L = [l.rstrip('\n').split('|') for l in open('songs.txt', encoding='utf-8') if l.strip()]
used = set()
for f in L:
    f += [''] * (9 - len(f))
    c, s = f[0], f[1]
    if c == '발라드': m = 'C'
    elif c in ('K-POP', '록·밴드'): m = 'U'
    elif (c, s) in DEF_U: m = 'U'
    elif (c, s) in DEF_C: m = 'C'
    else: m = ''
    for i, mm, a in ia.get(f[2], []):
        if a.lower() == f[3].lower(): m = mm
    for i, mm, a in im.get(f[2], []):
        if a.lower() in f[3].lower(): m = '' if mm == '-' else mm; used.add(i)
    f[8] = m
miss = [man[i] for i in range(len(man)) if i not in used]
open('songs.txt', 'w', encoding='utf-8').write('\n'.join('|'.join(f).rstrip('|') for f in L) + '\n')
print('지정 안 맞은 줄', miss)
print(collections.Counter((f[0], f[8]) for f in L if f[0] != 'J-POP'))
