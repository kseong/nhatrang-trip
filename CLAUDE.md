# 나트랑 가족여행 안내 페이지

가족 11명이 폰으로 보는 여행 안내 페이지 (2026-12-23 ~ 12-30, Mia Resort Nha Trang).
작성자 성기애(Kiae). 대화는 한국어로 한다.

## 빌드

    python3 gen.py      # site/index.html 생성 (외부 패키지 불필요)

- `gen.py` 가 유일한 원본이다. `site/index.html` 은 결과물이므로 직접 고치지 않는다.
- `gen.py` 끝에서 `post.py` 를 실행한다 (페이지 내 링크 걸기, 이모지, 떠 있는 메뉴 버튼, 섹션 접기).
- 그다음 `chat.py` 를 실행한다: "💬 물어보기" AI 챗봇 대화창을 넣고, 페이지 본문(한국어)을 `worker/knowledge.txt` 로 뽑는다 (챗봇이 아는 내용, 공개 사이트에는 안 올라감).
- `site/` 폴더가 배포 대상이다. 파일 하나로 된 정적 페이지, 서버 없음.

## 배포 (Kiae 에게 묻지 않고 알아서 한다)

- 공개 주소: https://kseong.github.io/nhatrang-trip/ (저장소 github.com/kseong/nhatrang-trip, 공개).
- 고친 뒤에는 `python3 gen.py` 로 빌드가 통과하는지 확인하고, 커밋하고, push 까지 한다. Kiae 에게 명령어를 실행하라고 하지 않는다.
- `main` 에 push 하면 `.github/workflows/pages.yml` 이 빌드해서 배포한다 (1분 안팎).
- 클라우드(claude.ai/code, 폰 앱)에서 작업해 `claude/` 나 `main-` 으로 시작하는 브랜치에 push 하면 `.github/workflows/auto-merge.yml` 이 main 에 합치고 배포까지 한다. PR 을 만들 필요 없다.
- 끝나면 바뀐 내용과 공개 주소를 짧게 알린다.

## 디자인 (2026-12-12, "B 맑은 바다")

- 흰 바탕, 카드는 옅은 하늘색 면(테두리 없음), 강조색 바다색 `#0b6e8a`, D-day 만 산호색. 다크 모드도 같은 계열.
- 폰트 Pretendard 하나 (제목도 고딕). 기본 16px, "글자 크게" 19px. 굵기는 제목·시간 700, 나머지 강조 600.
- 바로가기는 3칸 격자. 바로가기·목차·섹션 제목에 이모지를 붙인다 (Kiae 가 원함).
- 위에는 언어 선택만. "글자 크게"와 화면(자동·밝게·어둡게)은 떠 있는 "목차" 안에 있다 (`nt-theme`).
- 처음 열면 한국어 (브라우저 언어와 무관). 영어는 고른 사람만.

## 구조

- `t(ko, en)` : 한국어/영어 문구 한 쌍. 모든 문구는 두 언어로 쓴다. 언어 전환은 CSS 로 처리.
- `place(...)` : 갈 곳·식당 카드. 카드 id 는 `p-<영어 이름 슬러그>`. `vn=` 현지 이름, `menu=` 대표 메뉴, `price=` 가격대, `img=` 사진, `q=` 구글맵 검색어.
- `day()/li()` : 날짜별 일정. `idea` 항목은 그날 맨 아래에 온다.
- 섹션 순서: summary(한눈에), where(위치 약도), prep(출발 전 준비), plan(일정), ideas(할 것 목록), resort, eat(꼭 먹을 것), places, shop, tips.
- `post.py` 의 `linkify()` 는 본문 속 장소 이름을 해당 카드로 연결하고, 없는 대상이 있으면 assert 로 실패한다. 카드를 지우거나 이름을 바꾸면 여기도 확인한다.
- f-string 안이라 CSS/JS 의 중괄호는 `{{ }}` 로 쓴다.
- 브라우저 저장: 언어 `nt-lang`, 큰 글씨 `nt-big`, 체크리스트 `nt-<id>` (localStorage).

## 지켜야 할 것 (Kiae 가 정한 것)

- 모든 연령이 쓰기 쉽게: 읽기 편한 글씨(기본 16px, 큰 글씨 옵션), 누르기 쉬운 버튼(44px 이상), 모바일 390px 기준, 가로 스크롤 없음.
- 한국어와 영어 둘 다. 식당·장소는 베트남어 현지 이름을 함께 적는다.
- "어르신" 같은 표현이나 지시하는 말투는 쓰지 않는다.
- 12/26, 12/28, 12/29 는 비워 둔다. 제안은 "할 것 목록"에 넣고, 날짜 안의 제안은 맨 아래에 둔다.
- 한식당은 넣지 않는다.
- 장소 카드 버튼은 "지도·사진 (구글맵)" 하나. 구글맵은 사진 탭으로 바로 가는 링크가 없다.
- 섹션은 접었다 펴는 방식, 표시는 chevron.
- 넣지 않는 것: 결제·카드·예약 금액 같은 개인 정보, 11번째 일행의 항공편·픽업.
- 새 장소를 넣을 때는 이름·위치·가격을 검색으로 확인하고, 확인 못 한 것은 Kiae 에게 알린다.

## 자주 하는 일

Kiae 가 인스타그램 스크린샷이나 메모를 주면: 가게 이름과 위치를 읽고 → 현지 이름·대표 메뉴·가격대를 확인하고 → `place(...)` 카드를 맞는 분류에 추가하고 → 빌드 → 배포.

## 공개 주소라서

- noindex 넣음. 남의 사진은 올리지 않는다 (예전 사진 3장은 로컬에만 있음). 사진을 넣으려면 Kiae 가 직접 찍은 사진만.
- 공개 저장소이므로 이 파일과 코드에 회사·업무 계정 정보, 결제 정보를 쓰지 않는다.

## 물어보기 챗봇 (2026-12-12)

- **지금은 페이지에 넣지 않음** (Kiae: "아직 배포하지 말자"). `chat.py` 의 `SHOW_ASK` 로 켠다. 켜기 전에 Kiae 에게 확인.
- 페이지 왼쪽 아래 "💬 물어보기" → Cloudflare Worker(`worker/`, 이름 `nhatrang-ask`) → Claude API. API 키는 Worker 비밀값에만 있다.
- 챗봇은 페이지에 적힌 내용만 안다 (배포할 때 만든 `worker/knowledge.txt`).
- Worker 배포(`.github/workflows/worker.yml`)는 지금 손으로만 실행한다. 켤 때 push 트리거와 auto-merge 의 실행 줄을 다시 넣는다.
- 쓰려면 가족 암호가 필요하다 (`FAMILY_CODE`). 처음 한 번 넣으면 폰에 저장된다 (`nt-ask-code`).
- GitHub 비밀값 4개: `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`, `ANTHROPIC_API_KEY`, `FAMILY_CODE`. 없으면 worker 배포는 건너뛴다.
- 로컬 시험 (Kiae 랩탑, Claude 가 실행):
  1. `worker/.dev.vars` 파일에 `ANTHROPIC_API_KEY=...` 와 `FAMILY_CODE=...` 두 줄 (git 에 안 올라감)
  2. `cd worker && npm install && npx wrangler dev` → http://localhost:8787
  3. 다른 창에서 `NT_SHOW_ASK=1 NT_ASK_URL=http://localhost:8787 python3 gen.py && python3 -m http.server 8000 -d site`
  4. 브라우저에서 http://localhost:8000 열기 (file:// 로 열면 서버가 막는다)
  - 시험 후 그냥 `python3 gen.py` 로 다시 빌드해 두기.
- Worker 주소는 `chat.py` 의 `ASK_URL`. 비어 있으면 대화창에 "준비 중"이 나온다. 첫 배포 뒤 Actions 기록의 `WORKER_URL=` 을 보고 넣는다.

## 아직 안 정해진 것

- "제안하기" 버튼 (가족이 Kiae 에게 의견 보내기): 호스팅에 따라 Google Form 링크나 카카오톡 링크로.
- "가고 싶어요" 숫자 세기: 서버가 없어 불가. 대안은 카카오톡 투표나 구글맵 공유 목록.
- 성탄 미사 시간: 2026년 일정 미발표. Kiae 가 링크를 주기로 함.
- 확인 안 된 것: 몽억·쏨비엔·타오티엔의 베트남어 철자, 한치·쥐포 가격, 망고빙수 가게.
