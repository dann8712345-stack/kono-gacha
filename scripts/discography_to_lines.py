# 디스코그래피 목록을 songs.txt 줄 형식으로 바꾼다
# 사용법: python3 scripts/discography_to_lines.py 입력.txt 출력.txt
# 입력: "@장르|세부|가수" 줄 다음에 "제목|연도" 줄들. 2025년 이후 곡은 최신곡(N) 표시
import sys,re
out=[];g=None
for raw in open(sys.argv[1],encoding="utf-8"):
    l=raw.strip()
    if not l or l.startswith("#"): continue
    if l.startswith("@"): g=l[1:].split("|"); continue
    t,_,y=l.partition("|"); t=t.strip().strip('"')
    m=re.search(r"\(([^()]*[가-힣][^()]*)\)\s*$",t)
    if m and not re.search("[가-힣]",t[:m.start()]): t=m.group(1).strip()
    t=re.sub(r"\s+\((feat|Feat|featuring)[^)]*\)","",t)
    y=y.strip(); n="N" if y.isdigit() and int(y)>=2025 else ""
    out.append("|".join([g[0],g[1],t,g[2]]+([n] if n else [])))
open(sys.argv[2],"w",encoding="utf-8").write("\n".join(out)+"\n"); print(len(out))
