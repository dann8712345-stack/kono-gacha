# 코노 갸차

코인노래방에서 **뭐 부를지 고민될 때** 장르나 기분만 고르면 곡을 랜덤으로 뽑아 주는 웹앱입니다.

- 바로 쓰기: GitHub Pages 주소 (아이폰은 Safari → 공유 → 홈 화면에 추가)
- 약 15,000곡: 발라드 · K-POP · 힙합 · 팝송 · J-POP · 록/밴드 · R&B

## 만든 이유

노래방에 가면 매번 "뭐 부르지?"에서 시간을 씁니다. 번호 검색 앱은 많지만, **부를 곡을 정해 주는** 앱은 없어서 직접 만들었습니다.

## 주요 기능

| 기능 | 설명 |
|---|---|
| 기분별 추천 | `신나는 노래`, `잔잔·감성`, `빅뱅·GD`, `최신곡` 중에서 고르기 |
| 장르·세부 장르 | 예: 힙합 → 붐뱁 / 싱잉랩 / 신나는 힙합 / 해외 힙합 |
| 하이라이트 10초 미리듣기 | 곡을 뽑으면 Apple 공개 미리듣기 음원에서 10초를 자동 재생 |
| 원곡 / MR 듣기 | 유튜브 검색으로 바로 연결 |
| 애창곡 · 직접 추가 | 브라우저(localStorage)에 저장 |
| 검색 | 제목, 가수, 한글/영문 가수명 별칭으로 검색 |

## 데이터 파이프라인

```
공개 데이터 수집 → 줄 형식으로 변환 → 중복 제거 → 분위기(신나는/잔잔) 분류 → songs.txt → 웹페이지가 불러옴
```

| 단계 | 파일 | 하는 일 |
|---|---|---|
| 빌보드 가져오기 | `scripts/billboard_import.py` | 빌보드 Hot 100 기록에서 1975년 이후 40위 안 곡 등을 고르고, 스포티파이 장르로 팝송/해외 힙합/해외 R&B를 나눔. 에너지·밝기·댄스 수치로 신나는/잔잔 판단 |
| 디스코그래피 변환 | `scripts/discography_to_lines.py` | 가수별 곡 목록을 songs.txt 줄 형식으로 바꿈 |
| 중복 제거 추가 | `scripts/add_list.py` | 제목 정규화(소문자, 기호·괄호 제거)와 가수명 별칭(빅뱅=BIGBANG 등)으로 이미 있는 곡은 건너뜀 |
| 분위기 적용 | `scripts/apply_mood.py` | 장르 기본값 → 음원 수치(`data/mood_auto.txt`) → 수동 지정(`data/mood.txt`) 순서로 덮어씀 |
| 페이지 빌드 | `scripts/build_site.py` | `scripts/template.html`을 `index.html`로 만듦 |

`songs.txt` 한 줄 형식:

```
장르|세부장르|제목|가수|최신곡(N)|TJ번호|한국어제목|검색별칭|분위기(U/C)
```

## 기술 스택

- 프론트엔드: HTML, CSS, JavaScript (프레임워크 없이 한 파일)
- 데이터 처리: Python 3
- 배포: GitHub Pages
- 미리듣기: iTunes Search API (공개 API, 키 불필요)

## 직접 실행해 보기

```bash
python3 scripts/apply_mood.py   # 분위기 다시 적용
python3 scripts/build_site.py   # index.html 생성
python3 -m http.server 8000     # http://localhost:8000 에서 확인
```

## 데이터 출처

- 빌보드 Hot 100 기록과 스포티파이 음원 특성: [TidyTuesday 2021-09-14](https://github.com/rfordatascience/tidytuesday/tree/master/data/2021/2021-09-14)
- 가수별 곡 목록: [위키백과](https://ko.wikipedia.org) (CC BY-SA)
- 일본 곡 TJ 번호: [ghkim887/karaoke-search](https://github.com/ghkim887/karaoke-search) (MIT)
- 미리듣기 음원: Apple iTunes Search API (재생만 하며, 음원을 저장하지 않음)

곡 제목·가수명 같은 정보만 담고 있으며, 음원이나 가사는 포함하지 않습니다.

## 한계와 개선할 점

- 해외 곡 장르는 **가수 단위** 스포티파이 장르라서, 팝/R&B 경계가 애매한 가수가 있습니다.
- 모든 곡이 TJ에 있는지는 확인하지 못했습니다.
- 국내 힙합·R&B는 공개 자료가 적어 해외 곡보다 적습니다.
- 다음 목표: 곡 데이터를 DB로 옮기고 백엔드 API + React 프론트로 분리하기, 애창곡 기반 비슷한 곡 추천

## 만든 방식

AI(Claude)와 함께 초안을 만들고, 데이터 기준과 분류 결과를 직접 검토·수정했습니다.
