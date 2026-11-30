# 1쪽 훅용 뉴스 조사

- 작성: Cursor, 2026-11-30
- 구성안: `docs/pdf_outline_4-5p.md` 1쪽
- 방법: 출발점 TOML `[[sources]]` → WebFetch로 원문 확인. (이 세션에서 WebSearch는 승인 거절로 쓸 수 없어, 알려진 URL·검색 결과 목록·위키를 직접 열었다.)

## 짧은 요약

1. 맘다니는 2025-11-04 시장에 당선·2026-01-01 취임. Adam Carlson 개표 스레드는 「임차 다수 지역 +20%p」.
2. RGB는 2026-06 7대 1로 1·2년 계약 0% 동결(10/1부터). 집주인 소송 → 2026-11-25 Lantry 판사 기각(동결 유지, 시장 약속은 「무모」).
3. 2026-01 한파에 난방·온수 민원 약 8만 건(월간 최고) — City Limits 원문.
4. AOC 의심 우편물: amNY 검색 목록에 2026-10-20 기사 제목 확인. **본문은 열리지 않음**(헌츠포인트 여부는 미확인).
5. 훅 추천: ① 임차+20%p ↔ 311 세입자 지도 ② 동결·판결의 반전 ③ 1월 난방 대란.

---

## 후보 목록 (8개 이상)

### 후보 1. 맘다니 당선·취임 · 세입자 지역 득표

| 항목 | 내용 |
|---|---|
| 무슨 일 | Zohran Mamdani가 2025년 뉴욕시장 선거에서 당선. 총득표 약 50.4%(Cuomo 41.6%, Sliwa 7.1%). 시 역사상 첫 무슬림·아시아계 시장. |
| 언제 | 총선 2025-11-04. 취임 **2026-01-01**(위키: Assumed office January 1, 2026). |
| 세입자·약 20%p | Adam Carlson(2025-11-06) 스레드: 「Mamdani won areas where most people rent **by 20 pts**」. 자가 다수 지역은 Cuomo가 14%p. CBS 동네별 지도는 자치구·세대 서술은 있으나 「20%p」 숫자는 없음. |
| 출처 | https://en.wikipedia.org/wiki/Zohran_Mamdani · https://en.wikipedia.org/wiki/2025_New_York_City_mayoral_election · https://threadreaderapp.com/scrolly/1986272331451273542 · https://www.cbsnews.com/news/nyc-mayoral-race-neighborhood-map |
| 상태 | `원문 확인`(위키·스레드·CBS) |
| 311과 이어지는 한 줄 | 임차율이 높은 동네 = 맘다니 표도, 311 민원도 함께 높다(q017). |
| 청중이 놀랄 포인트 | 「세입자의 표로 시장이 바뀌었다」는 숫자(+20%p)가 있다. |
| 반전 | 민원이 많은 동네가 맘다니를 찍었다기보다, 둘 다 「세입자가 많은 동네」라서 같이 움직인다. |
| 사진·지도·그래프 | CBS/NYT 선거 지도와 311 민원율 지도를 나란히. |

교차: q017.toml 배경도 「약 20%p」로 같은 초기 개표를 쓴다.

---

### 후보 2. RGB 임대료 2년 동결 표결

| 항목 | 내용 |
|---|---|
| 무슨 일 | Rent Guidelines Board가 안정화 아파트(약 100만 호) 1년·2년 계약 인상률 **0%**. 2년 계약 동결은 1969년 위원회 창설 이후 **처음**. 표결 **7–1**. 집주인 쪽 위원 Christina Smyth가 표결 당일 사임. |
| 언제 | 표결 **2026-06-25**(Gothamist·amNY). 적용: **2026-10-01 ~ 2027-09-30**에 시작되는 계약. |
| 출처 | https://gothamist.com/news/nyc-rent-guidelines-board-approves-2-year-rent-freeze-fulfilling-mamdani-campaign-pledge · https://www.amny.com/housing/rent-guidelines-board-approves-rent-freeze-06262026/ |
| 상태 | `원문 확인` |
| 311과 이어지는 한 줄 | 동결 적용 첫날=법정 난방 시즌 첫날. 10월 난방 민원 주별 937→3,575→6,197→10,627(q013). 「동결 때문에 민원이 폭증했다」는 오독이 쉽다. |
| 청중이 놀랄 포인트 | 시장이 직접 표결하지 않는다 — 위원 임명으로만 영향. |
| 반전 | 동결이 「시작」된 10월에 민원이 뛴 것은 기온·시즌 효과일 가능성이 크다. |
| 사진·지도·그래프 | 10월 주별 난방 민원 막대 + 「10/1 = 동결·난방시즌」 표시. |

교차 차이: Gothamist 「Mamdani named **six** of nine」 vs amNY 「appointed **five**」. City Reporter 판결 기사는 six. → **6명 쪽이 후속 기사와 맞음.** 출발점 q013 sources와 동일 URL.

---

### 후보 3. 집주인 소송 · 2026-11 판결

| 항목 | 내용 |
|---|---|
| 무슨 일 | 집주인들이 RGB 동결을 Article 78로 제소. 맨해튼 Supreme Court **Brendan Lantry** 판사가 **기각**. 동결은 「rational basis」로 유지. 동시에 시장의 동결 공약을 「reckless and irresponsible」라며, 시장에게 단독으로 동결할 권한이 없다고 씀. |
| 언제 | 소송 제기 보도 **2026-07-22**(The Real Deal). 판결 **2026-11-25**. |
| 원고 수 차이 | Real Deal: **six** landlords. Political.org·q022: **seven**. → 둘 다 적고 차이 표시. |
| 출처 | https://therealdeal.com/new-york/2026/07/22/landlords-sue-rgb-over-mamdanis-rent-freeze/ · https://www.thecityreporter.nyc/2026/11/25/rent-freeze-ruling-landlords-affordability-living-costs/ · https://political.org/2026/11/25/judge-upholds-mamdani-rent-freeze-but-says-mayor-had-no-power-to-promise-it/ |
| 상태 | `원문 확인`(세 매체) |
| 311과 이어지는 한 줄 | 「시장이 동결했다」는 말과 「RGB가 표결했다」는 제도를 가르는 데이터·제도 수업(q022). |
| 청중이 놀랄 포인트 | 동결은 이겼는데 판사가 시장을 꾸짖었다 — 「승소+망신」. |
| 반전 | 선거 공약의 법적 한계가 판결문에 적혔다. |
| 사진·지도·그래프 | 「동결 유지 / 권한 없음」 두 칸 카드. |

---

### 후보 4. 맘다니 정부 난방·세입자 정책 (한파 대응)

| 항목 | 내용 |
|---|---|
| 무슨 일 | 2026-01 한파 때 난방·온수 311이 **약 8만 건**(2010년 기록 이후 월간 최고). 1월 마지막 주 7일 **3만 건**. HPD 「all-hands-on-deck」. 시장실 대변인 Matt Rauschenbach: 세입자 편에서 단속·점검을 손보겠다고 함. 캠페인 때 「검사 일정 예약·문자 알림」 공약이 있었다고 City Limits가 인용. |
| 언제 | 기사 2026-02-03(City Limits). 한파는 2026-01. |
| 출처 | https://citylimits.org/amid-nyc-cold-snap-tenants-report-most-no-heat-complaints-on-record/ |
| 상태 | `원문 확인` |
| 311과 이어지는 한 줄 | 감사관 「만성 난방 건물」·HPD 단속이 바로 311 숫자로 보인다. |
| 청중이 놀랄 포인트 | 한 아파트 43℉에서 검사관이 위반을 잡았다(Flatbush 사례). |
| 반전 | 「민원이 많다 = 행정이 일한다」가 아니라 「민원이 쌓여도 출입·일정 때문에 닫히는」 구조. |
| 사진·지도·그래프 | 1월 일별·월별 난방 민원 곡선. |

HPD 단속 전용 보도자료 URL은 이 세션에서 **확인 못 함**(시장실 뉴스 목록만 열림).

---

### 후보 5. AOC (NY-14) · 2026-10 의심 우편물

| 항목 | 내용 |
|---|---|
| 무슨 일 | amNY 검색 결과에 「AOC latest NY lawmaker to receive envelope with suspicious white powder amid nationwide investigation」(**Posted on October 20, 2026**)가 뜸. Bing News에도 Ocasio-Cortez·Garcia가 의심 서한을 받았다는 헤드라인. |
| 언제 | 목록 기준 **2026-10-20**. |
| 헌츠포인트 | q026.toml은 「브롱크스 헌츠포인트 사무실 앞」으로 적음. **기사 본문을 열지 못해** 장소·「앞」 여부를 원문으로 교차 확인하지 못함. |
| 출처(목록) | https://www.amny.com/?s=AOC+latest+NY+lawmaker+suspicious+white+powder · Bing News 헤드라인 |
| 상태 | `기사 인용`(검색 목록·헤드라인만) — **본문 미확인** |
| 311과 이어지는 한 줄 | NY-14 민원이 많아도 연방 하원의원은 쓰레기·난방을 단속하지 않는다(q025·q028). 사건 뒤 「Non-Emergency Police」 일일 건수는 너무 작아 인과를 말하기 어렵다(q026). |
| 청중이 놀랄 포인트 | 「민원 많은 지역구 = 의원이 일을 못한다」는 오독 퀴즈. |
| 반전 | 권한 없는 사람에게 숫자를 탓하는 것도 데이터 오용. |
| 사진·지도·그래프 | NY-14 지도 + 민원율 지도(권한 설명 말풍선). |

---

### 후보 6. Vital City — 폭설과 스태튼아일랜드 311

| 항목 | 내용 |
|---|---|
| 무슨 일 | 2026-02-23 폭설 다음 날 시 전체 311 약 **15,387**건. 스태튼아일랜드 눈·얼음 **3,546**건 vs 맨해튼 **146**건. 인구 10만 명당 약 **715 vs 9**(약 83배). 같은 날 브롱크스는 난방 민원에서 1위. |
| 언제 | 폭설 2026-02-22~23. 기사 2026-03-02. |
| 출처 | https://www.vitalcitynyc.org/snow-complaints-staten-island-nyc/ |
| 상태 | `원문 확인` |
| 311과 이어지는 한 줄 | 「누가 신고하나」와 「어디에 제설차가 오나」가 갈린다. |
| 청중이 놀랄 포인트 | 평소 민원이 가장 적은 자치구가 하루 만에 1등. |
| 반전 | 맨해튼은 도어맨·BID가 치우니 311을 덜 부른다. |
| 사진·지도·그래프 | 자치구별 눈 민원 막대. |

---

### 후보 7. 감사관 Turn Up the Heat 2025 Update (보도·원문)

| 항목 | 내용 |
|---|---|
| 무슨 일 | 만성 난방 문제 건물 **901곳**(7년). HSP 후 다음 해 난방 신고 **46%** 감소(2022–24 분석). 2022–24 연평균 난방 민원 **203,920**건(이전 5년 대비 +17.3%). |
| 언제 | 보고서 게시 **2025-03-03**. |
| 출처 | https://comptroller.nyc.gov/reports/turn-up-the-heat-2025-update/ |
| 상태 | `원문 확인` |
| 311과 이어지는 한 줄 | 「소수 건물이 겨울마다 얼어 있다」— 1·2번 발표의 핵심 숫자. |
| 청중이 놀랄 포인트 | 901곳 중 **20%**는 7년 동안 위반·단속이 한 번도 없었다. |
| 반전 | HSP 46%는 「성공」이지만, 이전 분석(63%)보다 **덜** 효과적이었다(이행 문제). |
| 사진·지도·그래프 | 브롱크스·할렘 만성 건물 지도. |

자세한 정의는 `papers_to_replicate.md`.

---

### 후보 8. City Limits — 난방 민원 사상 최고(2025년 기록 경신)

| 항목 | 내용 |
|---|---|
| 무슨 일 | 후보 4와 같은 기사. 2026-01이 2025-01 기록을 **1.2만 건 이상** 경신. 열·온수 민원은 전년 대비 +12%, 2016년 대비 +60%(기사 인용 HPD·자체 집계). |
| 출처 | 위 City Limits URL |
| 상태 | `원문 확인` |
| 311과 이어지는 한 줄 | 「신고가 느는 것」이 문제 증가인지 신고 문화·홍보 증가인지 가르기 어렵다. |

---

### 후보 9. (보조) 젠트리피케이션·소음 민원 — BuzzFeed 2018

| 항목 | 내용 |
|---|---|
| 무슨 일 | 젠트리파이 중인 Tract에서 삶의 질(소음 등) 민원이 더 많다. 하루 100건까지 치솟은 할렘 블록 사례. |
| 출처 | https://www.buzzfeednews.com/article/lamvo/gentrification-complaints-311-new-york |
| 상태 | `원문 확인` |
| 비고 | 2018년이라 2025–26 「뉴스 훅」보다는 2쪽 논문·이야기 재료. |

---

## 훅 추천 순위 3개

1. **임차 +20%p ↔ 311 세입자 지도**  
   이유: 구성안 1쪽 문장과 직결. Carlson·위키·CBS로 교차 가능. 「민원에 지쳐 맘다니를 뽑았다?」 퀴즈로 반전(공통원인=임차율).

2. **동결 표결 → 소송 → 「동결은 유지, 시장 권한은 없었다」**  
   이유: 한 줄에 드라마·제도·판결이 들어간다. Gothamist·City Reporter·Political.org로 숫자·날짜 확정. 10월 난방 급증과 겹쳐 「잘못된 인과」 교육.

3. **2026-01 난방 민원 월간 최고(약 8만)**  
   이유: 숫자 충격이 크고, 감사관 901곳·HPD 단속 이야기로 바로 넘어간다. City Limits 원문 확인.

(AOC 사건은 본문 미확인이라 3순위 밖. 본문을 열면 구성안 훅 3번으로 올릴 수 있다.)

---

## Claude 확인 필요

- WebSearch가 전면 거절되어, AOC 헌츠포인트·정확한 날짜·「사무실 앞」 여부는 **amNY 본문·제2 매체**로 다시 열어야 함.
- RGB 위원 임명 수(5 vs 6), 소송 원고 수(6 vs 7) — 판결문 PDF가 있으면 확정.
- 맘다니 HPD·Heat Sensor 전용 보도자료 URL.
- Adam Carlson 「20 pts」가 최종 개표에서도 유지되는지(스레드는 93% precinct 기준).
