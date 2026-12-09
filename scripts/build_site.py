# scripts/template.html 을 완전한 HTML 문서(index.html)로 만든다.
# template 앞부분(<title>, <meta>, <link>, <style>)은 <head>로, 나머지는 <body>로 들어간다.
from pathlib import Path
root = Path(__file__).resolve().parent.parent
tpl = (root / "scripts" / "template.html").read_text(encoding="utf-8")
cut = tpl.index('<div class="wrap">')
head, body = tpl[:cut], tpl[cut:]
songs = (root / "songs.txt").read_text(encoding="utf-8").strip().splitlines()
assert all(len(l.split("|")) >= 4 for l in songs), "songs.txt 줄 형식 오류"
html = ('<!doctype html>\n<html lang="ko">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
        + head + '</head>\n<body>\n' + body + '</body>\n</html>\n')
(root / "index.html").write_text(html, encoding="utf-8")
print("index.html 생성 /", len(songs), "곡")
