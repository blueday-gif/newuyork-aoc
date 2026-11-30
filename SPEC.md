# SPEC — 「최종 발표」 5쪽 대시보드 (2번 발표)

- 작성: Claude(총감독), 2026-11-30. 앞 단계 명세(Phase 4)는 git 기록에 있다(`a1de346`).
- 계획: `docs/final_dashboard_plan.md`. 브랜치: `feat/final-talk`(Claude가 만들어 둠). 작업 폴더: `G:\내 드라이브\newyork`.
- **Cursor는 파일만 쓴다.** 터미널 명령(python, pytest, ruff, git, pip, streamlit)을 실행하지 않는다. 실행·테스트·브라우저 확인·커밋은 Claude가 한다.
- 목표: 질문 앱에 「최종 발표」 메뉴 묶음(5쪽)을 더한다. 발표 화면으로 쓸 만큼 **화려하고 완성도 높게**, 하지만 숫자는 한 글자도 지어내지 않는다.

## 0. 꼭 지킬 것

1. **숫자·문장은 `questions/content/final_talk.toml`과 `questions/data/final/`에서만 읽는다.** 페이지 코드에 숫자나 해설 문장을 새로 쓰지 않는다(축 이름, 범례, 짧은 UI 문구는 예외). toml 문장은 마크다운이다(`**굵게**`).
2. **import는 `streamlit`, `pandas`, `altair`와 표준 라이브러리만.** plotly·folium·pydeck·geopandas 금지(`questions/tests/test_deploy.py`가 막는다). 지도는 altair `mark_geoshape`로 그린다.
3. 절대 경로 금지. 경로는 `Path(__file__)` 기준. 파일 이름에 `parquet` 같은 글자를 쓰지 않는다(test_deploy가 문자열을 검사한다).
4. 기존 질문 앱 화면·숫자·테스트는 바꾸지 않는다. `questions/app.py`는 내비게이션만 고친다.
5. 첫 렌더링 2초 이내. 자료 읽기는 `@st.cache_data`.
6. 한국어 화면. 「~다」 체. 가상 자료 없음.

## 1. 파일 담당

| 파일 | 담당 | 작업 |
|---|---|---|
| `SPEC.md`, `docs/`, `questions/content/final_talk.toml`, `questions/data/final/**`, `questions/replicate/build_final_data.py` | Claude | Cursor는 읽기만 |
| `questions/components/final_ui.py` | Cursor | 신규: 공통 디자인·차트 도우미 (2장) |
| `questions/app_pages/final_1.py` ~ `final_5.py` | Cursor | 신규: 5쪽 (3장) |
| `questions/app.py` | Cursor | 내비게이션을 묶음으로 (4장) |
| `questions/tests/test_final.py` | Cursor | 신규: 렌더링·숫자 테스트 (5장) |
| 그 밖의 모든 파일 | 없음 | 고치지 않음 |

## 2. `questions/components/final_ui.py` — 디자인 시스템

```python
FDIR: Path            # questions/data/final
CONTENT: dict         # final_talk.toml 전체 (tomllib, 캐시)
PALETTE = {"navy": "#13294b", "blue": "#2457a7", "sky": "#4f8fd8", "teal": "#1f9e89",
           "orange": "#e07b39", "rose": "#c94f6d", "violet": "#8e5cc4", "gray": "#6b7a8f", "ink": "#263445"}
QUARTILE_COLORS = ["#0b3c8c", "#2f6fd0", "#7fa9e6", "#c5d7f2"]   # Q1(저소득)가 가장 진하다

def content() -> dict                       # toml 읽기(cache_data, mtime 키)
def load_csv(name: str) -> pd.DataFrame     # FDIR/name, cache_data
def load_geojson(name: str) -> dict         # FDIR/name, cache_data
def inject_css() -> None                    # 페이지마다 한 번. st.html("<style>…</style>")
def hero(step: str, nav: str, title: str, lead: str) -> None
def step_progress(current: int) -> None     # 01~05 진행 막대(현재 쪽 강조, 각 칸은 st.page_link)
def stat_card(label: str, value: str, text: str = "", tone: str = "blue", source: str = "", url: str = "") -> None
def paper_card(p: dict) -> None             # 1쪽 논문 카드
def callout(text: str, kind: str = "twist") -> None   # twist(주황), note(회색), key(파랑)
def section(title: str, text: str = "") -> None
def compare_table(header: list[str], rows: list[list[str]]) -> None   # HTML 표, 줄무늬
def chip_row(words: list[str], highlight: set[str] = frozenset()) -> None
def pager(prev_page: str | None, next_page: str | None) -> None       # 아래쪽 이전/다음 st.page_link
def alt_theme() -> None                     # alt.themes 등록·사용: 글꼴 크기, 축 색, 격자 옅게, 배경 투명
```

디자인 지침:
- **hero**: 전폭 배너. 남색→파랑→청록 대각 그라데이션(`linear-gradient(120deg, navy, blue 55%, teal)`), 흰 글씨, 둥근 모서리 18px, 왼쪽 위에 큰 반투명 숫자(`step`, 64px), 그 옆 작은 대문자 라벨(`nav`), 제목 30~34px 굵게, `lead`는 17px(마크다운 굵게는 `<strong>`로 바꿔 넣는다. 간단한 `**…**` → `<strong>` 치환 함수를 둔다).
- **카드**: 흰 바탕, 둥근 14px, 옅은 그림자, 위쪽 4px 색 띠(tone), hover 시 살짝 떠오름(`transform: translateY(-2px)`). 큰 숫자는 34~40px 굵게, tone 색.
- **callout twist**: 주황 왼쪽 띠 + 옅은 주황 배경, 앞에 「반전」 배지.
- **step_progress**: 5칸 가로 막대. 지난 칸 파랑, 현재 칸 진한 남색+굵게, 남은 칸 회색. 칸 이름은 toml `[pN].nav`.
- 반응형: 카드 묶음은 `st.columns`로. 좁은 화면에서도 글이 잘리지 않게 `word-break: keep-all`.
- 모든 HTML 문자열에 들어가는 toml 문장은 `html.escape` 뒤에 굵게 치환만 적용한다(링크는 `<a href>`로 따로).
- 차트: altair, 높이 280~360, 툴팁 필수, 제목은 차트 안이 아니라 `section()`으로.

## 3. 페이지 (각 페이지 시작: `inject_css(); alt_theme(); hero(...); step_progress(n)`, 끝: `pager(...)`)

### `final_1.py` — 논문으로 본 311 (`[p1]`)
1. 훅 띠: `p1.hooks` 3개를 `stat_card`로 한 줄(출처 작게, 링크).
2. 「311만 볼 때의 문제 → 연구자의 해법」 안내 한 줄(`section`).
3. 논문 카드: `p1.papers`에서 `minor`가 아닌 5개를 3열·2열 격자로, `minor=true`(BayFlood)는 마지막에 작게.
   - `paper_card`: 맨 위 작은 「문제」 태그(`problem`), 제목(`title`, 22px), `who`·`venue`(회색), 큰 숫자(`number`)+라벨, 그 아래 세 줄 「어떻게 풀었나 / 무엇을 찾았나 / 남은 한계」(`how`, `found`, `limit`, 아이콘과 함께), 원문 링크(`url`이 비면 생략).
   - 감사관 카드의 `limit`에는 「→ 2쪽」이 있다. 이 카드만 테두리를 주황으로 강조.
4. `p1.bridge`를 큰 글씨 key callout으로.
5. `p1.quiz`는 `st.expander(title)` 안에 목록.

### `final_2.py` — 외국 데이터 재현 (`[p2]`)
`st.tabs([p2.heat.tab, p2.noise.tab])`

난방 탭:
- 자료 설명(`heat.data`) 작게.
- 숫자 카드 4개: 「7시즌 내내 만성」 = heat_chronic.csv의 947과 1,121(→ "947곳", 보조 "1,121곳 중 84.5%"), 「감사관(2017~24)」 "901곳"(보조 "1,283곳 중 70%"), 「목록이 짚은 신고일」 heat_seasons의 list_share_days 최소~최대를 %로("18.7~21.5%"), 「무작위 대비」 times_random 최소~최대("5.1~8.7배"). **값은 CSV에서 계산해 포맷한다.**
- ① `chronic_title/text` + 차트: 두 묶음 막대(우리 1,121→947, 감사관 1,283→901). 감사관 값은 toml에 없으니 heat_chronic.csv 마지막 행 문자열을 화면 문구로만 쓰고, 막대 값 1283·901은 상수 `COMPTROLLER = (1283, 901)`로 두고 주석에 출처 URL(p1 감사관 카드)을 단다.
- ② `list_title/text` + 차트: 시즌별 묶음 막대(목록 / 세대 수 많은 순 / 무작위), 값은 `*_share_days`. 위에 `st.segmented_control`로 「신고일 / 위반」 전환(`*_share_violations`). 막대 위 % 라벨. `list_note`는 note callout.
- ③ `rtm_title/text` + 차트: 해마다 두 집단(heat_rtm.group)의 `change`(%)를 나란히 막대, 0 기준선, 음수는 아래로. 2020은 옅게 표시하고 툴팁에 「팬데믹 첫 겨울」. 추가로 기울기 차트(before_days → after_days, 집단별 색) 하나.
- `rtm_caveat` note callout, `punchline` twist callout(크게).

소음 탭:
- 자료 설명(`noise.data`).
- ① `growth_title/text` + 차트: ramphal_growth.csv의 Q1·Q4 증가율(우리)과 논문(Q1 103, Q4 50; 상수 `PAPER_GROWTH`, 출처 p1 Ramphal 카드)을 나란히 막대.
- ② `gap_title/text` + 차트 두 개:
  - 분위별 7월 10만 명당 선(ramphal_july_by_year.csv, 색 QUARTILE_COLORS, 2020에 세로 규칙선+라벨 「팬데믹」, 2014에 점선+라벨 「311 체계 변경」).
  - 격차 선(ramphal_gap_by_year.csv): 점과 값 라벨(2010, 2019, 2020, 2026만 라벨), 1배 기준선.
- `caveat` note, `more` + `st.page_link("app_pages/talks.py", ...)`.

### `final_3.py` — 한국 데이터의 장벽 (`[p3]`)
- 「앞선 것」: `p3.strengths` 3개 stat_card(tone teal, 링크).
- 「막힌 것」: `p3.barriers` 3개 카드(tone rose, 번호가 제목에 있다).
- 서울판 Ramphal 차트: seoul_noise_growth.csv에서 item 3개 × group 4개의 `growth_pct` 묶음 막대(색 QUARTILE_COLORS, x축 item). 옆에 seoul_noise_total.csv의 `construction_share` 선(2016~2025, 75~85%, % 축).
- `p3.floor`: korea_floor_noise.csv 막대(연도, 2020 막대 주황 강조, 값 라벨, 2013~2015 없음은 그대로 비움), 아래 `note` 작게(출처 열은 툴팁).
- 비교표: `compare_table(["", "뉴욕 311", "한국"], p3.compare.rows)`.

### `final_4.py` — 강동구 (`[p4]`)
- 논문 인용 상자(`paper`, `paper_url`)와 `data_note`(note callout, 굵게).
- 5단계: `steps`를 가로 5칸 「단계 카드」(번호 원, 이름, 설명).
- 퍼널: `funnel_title/text` + gangdong/funnel.csv 가로 막대, **로그 축**, 막대 끝에 `count`와 `share`(%) 라벨, 「주소 결합」 막대 주황 강조.
- 키워드: gangdong/paper_keywords.csv에서 Table 2(서울 전체)·Table 4(고덕·강일) 두 가로 막대(실제 빈도), 「명칭」 막대 주황. 축 이름 「원문 빈도」.
- 토픽: `topic_title/text` + gangdong/paper_topics.csv의 Table 5 네 토픽을 카드로(라벨 + chip_row(keywords), 1번 토픽 강조). Table 3 다섯 토픽은 expander.
- 지도: `map_title/text` + altair 지도
  - 행정동 `gangdong/dong.geojson`(속성 `adm_nm`): 고덕1동·고덕2동·강일동은 파랑 채움, 나머지 옅은 회색, 흰 테두리, 툴팁 adm_nm.
  - 망월천 `gangdong/mangwolcheon.geojson`: 굵은 하늘색 선.
  - 시설 `gangdong/facilities.csv`: 점(category별 색·모양), `layer == "riverpark"`는 큰 주황 별 + 텍스트 라벨, 툴팁 name·category·note.
  - `project(type="mercator")`, 높이 460.
  - `map_note` 작게.
- 대비: `contrast_title` + `compare_table(["", "한국 민원", "뉴욕 311"], contrast)`.
- 평가 상자: `st.expander(p4.review.title, expanded=False)` 안에 목적 / 한계(목록) / 의의(목록) / 판단(key callout) / note.

### `final_5.py` — 제안과 맺음 (`[p5]`)
- 제안 3개 카드(아이콘, 제목, 글, 아래 작은 「근거: link」).
- 맺음 세 문장: 큰 번호(1·2·3)와 함께 세로로, 첫 문장 앞에 「결론」 라벨.
- `reflection`: 인용 스타일 상자.
- 출처: `p5.sources` 그룹별 목록(링크).
- pager는 다음 쪽 없이 「처음으로」(final_1).

## 4. `questions/app.py`

```python
pages = {
    "질문 앱": [ ...기존 5개 그대로... ],
    "최종 발표": [
        st.Page("app_pages/final_1.py", title="① 논문으로 본 311", icon=":material/menu_book:", url_path="final-1"),
        st.Page("app_pages/final_2.py", title="② 외국 데이터 재현", icon=":material/replay:", url_path="final-2"),
        st.Page("app_pages/final_3.py", title="③ 한국 데이터의 장벽", icon=":material/block:", url_path="final-3"),
        st.Page("app_pages/final_4.py", title="④ 강동구: 글과 위치", icon=":material/map:", url_path="final-4"),
        st.Page("app_pages/final_5.py", title="⑤ 제안과 맺음", icon=":material/flag:", url_path="final-5"),
    ],
}
```
기존 페이지의 제목·아이콘·url_path·default는 그대로 둔다.

## 5. `questions/tests/test_final.py`

- 5쪽 각각 `AppTest.from_file(app.py)` → `switch_page("app_pages/final_N.py")` → `run()` → `not at.exception`.
- 자료 대조(파일만 읽음):
  - `gangdong/funnel.csv` count = [82941, 50985, 14995, 1503, 21]
  - `gangdong/paper_keywords.csv`: Table 2 「공사」 23416, Table 4 「명칭」 1127
  - `heat_chronic.csv`: 1121, 947
  - `heat_seasons.csv` 6행, `list_share_days` 모두 0.18 이상 0.22 이하
  - `ramphal_gap_by_year.csv` 2010 = 1.40, 2019 = 2.36, 2020 = 3.05
  - `seoul_noise_growth.csv`: 소음진동 민원 Q1 12.7, Q4 27.5
- `final_talk.toml`: p1.papers 6개, 각 카드에 필수 키(problem, title, who, how, found, limit, number) 있음.
- 2쪽 렌더링 뒤 화면 metric 중 값이 「947곳」인 것이 있다.

## 6. 끝낼 때

마지막에 바꾼 파일 목록과, 명세와 다르게 한 점(있다면 이유)을 짧게 남긴다.
