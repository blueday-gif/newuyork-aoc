# 2쪽 논문 카드 — 원문 확인

- 작성: Cursor, 2026-11-30
- 구성안: `docs/pdf_outline_4-5p.md` 2쪽
- 대조: `questions/meta/papers.toml`(고치지 않음). 다른 점은 「papers.toml과 다름」으로 표시.

## 짧은 요약

1. **감사관 2025 Update**: 만성 건물=2017–21에 매 시즌 5회 초과이던 1,283동 중 **70%(901동)**이 2022–24에도 심각 → **7년**. HSP는 2022–24에 다음 시즌 민원 **평균 46%** 감소.
2. **Ramphal 등**: *Environmental Research* 2022(온라인 2021), DOI 10.1016/j.envres.2021.112254. 7월 저소득 +103%·고소득 +50%(2019→2020); 평년 +29%·+11%.
3. **Kontokosta 2017 arXiv**: 난방 위반 GB 분류 **정확도 75%**(2013–16 학습→2016–17). 과소신고=위반 예측↑·311 없음. **2021 SCS는 캔자스시티**(NYC 난방과 별개) — papers.toml과 다름.
4. **Liu·Bhandaram·Garg**: *Nat. Comput. Sci.* **2023-12-05**(Vol.4 pp.57–65). 「3배」=맨해튼 다운타운이 퀸스보다 **신고율 약 3배**(사건 특성 통제 후). 중복 신고로 지연 추정.
5. **ikrar**: 홈페이지에서 21.3M건·위반 12–44배 확인. 리프트 8.48·6유형 목록은 상세 페이지를 못 열어 **papers.toml·q072 의존**.

---

## 1. NYC Comptroller — *Turn Up the Heat: 2025 Update*

**서지:** Office of the New York City Comptroller (Mark Levine 사무실 페이지에 게시). *Turn Up the Heat: 2025 Update — Strengthening Enforcement of NYC’s Heat Laws*. 2025-03-03.  
URL: https://comptroller.nyc.gov/reports/turn-up-the-heat-2025-update/  
(2023 초판: https://comptroller.nyc.gov/reports/turn-up-the-heat/ )

**상태:** `원문 확인`

### 자료와 방법 (3줄)

1. HPD Open Data의 민원·위반·소송·긴급수리(ERP)를 2017-07 이후, 난방 시즌(10/1–5/31) 단위로 집계. NYCHA 제외 민간 건물.
2. 「만성」: 2017–2021 **다섯 시즌 모두** 시즌당 난방 민원 **5회 초과**인 건물 → 방법론 정리 후 **1,283동**(초판 1,077을 각주로 수정).
3. 개입 효과: 개입한 시즌 민원 수 vs **다음 시즌** 민원 수(평균·중앙값). HSP는 센서 가동 전후 비교.

### 핵심 숫자 (원문)

| 숫자 | 정확한 정의 (원문) |
|---|---|
| **901곳** | 1,283동(2017–21 매 시즌 5회 초과) 중 **약 70%**가 2022–24에도 심각한 난방 문제를 유지 → 임차인이 **최소 7년**(2017–2024) 동안 난방 부족을 겪음. |
| **20%** | 901동 중 HPD 위반·기타 단속이 **7년 내내 0건**. |
| **HSP 46%** | 2022–2024 분석: Heat Sensor Program 가동 **다음 해** 난방 민원 **평균 46% 감소**. 표에서는 2017–21 HSP를 **63%** 감소로 적어, 2022–24가 **17%p 덜 효과적**이라고 함. |
| 위반 62% / 소송 63% / ERP 58% | 2022–24: 각 개입 다음 시즌 민원 평균 감소율. |
| 연평균 민원 203,920 | 2022–24 시즌 평균. 2017–21 평균 162,908 대비 **+17.3%**. |
| 위반 전환 ~3% | 2017–24 평균. 2023 시즌 피크 **4.5%**(205,435건 중 9,217 위반). |

### 2023/「1,000곳·5년」과의 차이

| | 2023 초판(페이지 원문) | 2025 Update |
|---|---|---|
| 만성 정의 기간 | 2017–2021 5시즌, 매 시즌 5회 초과 | 같음 + 2022–24로 **잔존** 확인 |
| 만성 건물 수 | **1,077** | 방법론 통일 후 **1,283**(각주: HPD가 Complaints·Problems 데이터셋 병합) |
| 「7년·901」 | 없음 | 1,283의 70% = **901**, 7년 지속 |
| HSP 효과 | 설치 전 3년 평균 대비 이후 **평균 54%**(중앙 62%) 감소 | 2022–24 **46%**; 표의 과거 HSP는 **63%**로 재기술 |
| 위반 다음 시즌 | 평균 **46%** 감소(2017–20 표본) | 2022–24 **62%**; 표의 과거 구간은 **40%**로 재기술 |

**papers.toml과 다름:** papers.toml에 감사관 항목이 따로 없고, 구성안·q005가 「901·46%」를 가리킴. 초판 페이지의 54%/46%(위반)와 2025 표의 63%/40%가 **같은 개입을 다시 집계한 숫자**라 혼동하기 쉬움 — 발표에서는 **2025 Update의 901·HSP 46%**를 쓰고 「초판과 분모·재집계가 다르다」고 한 줄.

**한 줄 이야기 초안:** 「7년 동안 매 겨울 얼었던 건물 901곳 — 센서를 달자 다음 해 신고가 절반 가까이 줄었다. 그런데 다섯 곳 중 한 곳은 7년 내내 위반조차 없었다.」

**그림 아이디어:** 시즌×건물 히트맵(만성 901 vs 일반) + HSP 전후 막대(46%).

**우리 재현과 이음:** 구성안 3-2 — 2019–26 난방으로 「상위 만성」을 다시 세고, 센서 건물 200곳의 46% 중 **평균 회귀** 몫을 비센서 상위와 비교. q005는 한 시즌 5회 초과가 28.4%로, 감사관 1.5%(5시즌 연속)와 **정의가 다름**.

---

## 2. Ramphal, Dworkin, Pagliaccio, Margolis (2022)

**서지:** Bruce Ramphal, Jordan D. Dworkin, David Pagliaccio, Amy E. Margolis. “Noise complaint patterns in New York City from January 2010 through February 2021: Socioeconomic disparities and COVID-19 exacerbations.” *Environmental Research* 206 (2022) 112254.  
DOI: https://doi.org/10.1016/j.envres.2021.112254  
PMC: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8838876/  
(온라인 2021-10-22; NIHMS final edited form.)

**상태:** `원문 확인`(PMC 전문)

### 자료와 방법 (3줄)

1. NYC 311 소음 민원 2010-01-01 ~ 2021-02-28, **4,332,857**건 중 좌표 있는 **4,275,768**(98.7%)를 Tract에 지오코딩.
2. ACS 저소득 비율(소득/빈곤선 < 2)을 Tract 연속 변수로, 혼합효과로 월별 민원 건수 모형.
3. 팬데믹 더미(2020-03 이후)×월×저소득 비율 상호작용으로 격차 확대 검정.

### 핵심 숫자 (원문 Results)

- 저소득 사분위(51–98% low-income) 7월 평균 민원: **2010년 10건 → 2019년 36건** → 연평균 증가율 약 **+29%**.
- 고소득 사분위(5–24%): 7월 **5 → 10건** → 약 **+11%**.
- **2019→2020 7월:** 저소득 **+103%**, 고소득 **+50%**.
- (이 103·50·29·11이 papers.toml·구성안이 가리키는 네 숫자.)

**papers.toml과 다름:** 학술지명을 Environmental Research로 맞게 적음. 「400만 건 이상」은 초록의 over 4 million과 일치. 연도를 2022로 둔 것은 학술지 권호 기준(온라인 2021) — 둘 다 써도 됨.

**한 줄 이야기 초안:** 「도시가 조용해졌다는 해에, 가난한 동네의 7월 소음 신고만 두 배로 뛰었다.」

**그림 아이디어:** 소득 사분위×월 선 그래프(논문 Fig.2) + 우리 장기 재현 차트(`chart3_july_2010_2026.png`).

**우리 재현과 이음:** `questions/replicate/ramphal_report.md` — 2019→2020 방향 일치(재현 +124%/+74%). 논문이 안 말한 것: 저÷고 격차는 팬데믹 **전**부터 벌어짐(2010 1.4배→2019 2.4배). 한계: 저소득 Tract의 41%가 브롱크스.

---

## 3. Kontokosta 연구진 — 난방 과소신고 (2017) · 편향(2021)

### 3-A. 2017 (NYC 난방) — 발표 카드의 본류

**서지:** Constantine Kontokosta, Boyeong Hong, Kristi Korsberg. “Equity in 311 Reporting: Understanding Socio-Spatial Differentials in the Propensity to Complain.” Bloomberg Data for Good Exchange 2017.  
arXiv: https://arxiv.org/abs/1710.02452 · DOI via arXiv: 10.48550/arXiv.1710.02452

**상태:** `원문 확인`(arXiv HTML/PDF)

### 자료와 방법 (3줄)

1. 다가구(소유주 비거주) 건물 + HPD 난방·온수 위반·311 + PLUTO·ACS.
2. **Gradient Boosting Classifier**로 건물 단위 난방·온수 위반 가능성 예측. 학습: **2013–2016** 시즌. 예측 대상: **2016–17** 시즌. 불균형(위반 건물 5.14%) → under-sampling. **정확도 75%**.
3. 예측 위반 vs 실제 311 유무로 Type 1–4 분류. Type 2=위반 예측·신고 없음(과소), Type 3=예측 없음·신고 있음(과다).

### 핵심 숫자

- Type 2(과소) **19,317**동(표본의 13.8%) — 어퍼맨해튼·LES·부시윅 등.
- Type 3(과다) **7,498**동(5.4%) — UES·UWS·미드타운 등.
- 과소 vs 과다 t-검정: 과소 쪽 — 소수자 비율↑, 영어 제한↑, 실업↑, 중위소득·임대료↓(모두 p<.05).

**한 줄 이야기 초안:** 「보일러가 고장 날 법한 건물인데 311이 침묵하는 동네 — 저소득·히스패닉·영어 제한 지역에 몰려 있다.」

**그림 아이디어:** Type 2/3 커널 밀도 지도(논문 Fig.2–3) + 「위반 예측 vs 신고」 2×2.

### 3-B. 2021 *Sustainable Cities and Society* — 별개 도시

**서지:** Constantine E. Kontokosta, Boyeong Hong. “Bias in smart city governance: How socio-spatial disparities in 311 complaint behavior impact the fairness of data-driven decisions.” *Sustainable Cities and Society* 64 (2021) 102503.  
DOI: https://doi.org/10.1016/j.scs.2020.102503  
NSF PAR: https://par.nsf.gov/biblio/10314387

**상태:** `원문 확인`(초록·서지; ScienceDirect 전문은 타임아웃). 지리적 초점은 **Kansas City, Missouri**(311 + 주민만족도 조사 + 도로·코드 위반).

**papers.toml과 다름:** papers.toml은 「2017 arXiv · 2021 SCS」를 **한 줄**로 묶어 NYC 난방 과소신고처럼 적음. 실제로는 **(A) NYC 난방 2017**과 **(B) KC 2021**이 다름. 발표 카드는 (A)를 쓰고, (B)는 「다른 도시에서도 같은 논지」로만.

**우리 재현과 이음:** q036은 히스패닉 다수 Tract가 난방 민원을 **더** 냄 → Kontokosta 「과소」와 겉모순. q037·구성안: 과소는 「위반 대비」라서 절대 건수만으로는 안 가림. 재현 예정(위반÷신고).

---

## 4. Liu, Bhandaram, Garg (2023/2024 권호)

**서지:** Zhi Liu, Uma Bhandaram, Nikhil Garg. “Quantifying spatial under-reporting disparities in resident crowdsourcing.” *Nature Computational Science* **4**, 57–65 (2024). Published **05 December 2023**.  
DOI: https://doi.org/10.1038/s43588-023-00572-6  
arXiv: https://arxiv.org/abs/2204.08620

**상태:** `원문 확인`(Nature 페이지 + arXiv)

**papers.toml / 구성안과 다름:** 연도를 「2024」로 적는 것은 권호 기준 OK. 정식 온라인은 **2023-12-05**.

### 자료와 방법 (3줄)

1. NYC Parks(DPR) 임업 관련 주민 신고 **10만+**, 시카고 DOT·Water **90만+**.
2. **같은 사건(duplicate reports)**의 도착 간격으로, 사건 발생 시각을 몰라도 **신고율 λ**를 포아송으로 식별(첫 신고 이후 구간만 사용).
3. Zero-inflated Poisson + 공간·사건 공변량. 코드: https://github.com/nikhgarg/spatial_underreporting_crowdsourcing

### 「3배 빨리」의 정의

- 초록·서론: 동네에 따라 신고 속도에 **substantial spatial disparities** — 「**some neighborhoods report three times as quickly as do others**」(사건 특성 통제 후).
- 본문 예: Tract FE 기준 **맨해튼 다운타운이 퀸스보다 약 3배 높은 신고율**.
- 지연의 기댓값 = \(1/\lambda\). 「쓰러진 나무」는 DPR 임업 신고의 대표 사례(초록 downed trees).
- 소득·대졸·백인 비율·밀도와 **양의** 상관.

**한 줄 이야기 초안:** 「같은 쓰러진 나무인데, 부자 동네는 세 배 빨리 전화한다 — 중복 신고의 박자로 그걸 쟀다.」

**그림 아이디어:** Tract별 신고율 계수 지도(논문 Fig.1) + 「첫 신고→중복」 타임라인 스키마.

**우리 재현과 이음:** 소개만(구성안). 공개 코드·시카고 공개자료로 부분 재현 가능. NYC 주결과는 DPR 비공개 신고자 ID 필터 — Appendix는 공개 자료로 재현된다고 함.

---

## 5. ikrar.dev — 「건물 증후군」

**서지:** Ikrar Gempur Tirani. “NYC 311 pattern mining” (독립 프로젝트, 사이트 표기 2026).  
https://ikrar.dev / https://ikrar.dev/en

**상태:** `2차 정리`에 가깝 — **홈페이지 요약은 원문 확인**, 방법·6유형·리프트 상세 페이지는 **404·미발견**.

### 홈페이지에서 확인한 것

- 「Association mining and clustering on **six years** of NYC service requests」(표기 **21.3M** records).
- 「checked against independent housing inspection records」.
- 「Buildings with the **full six-complaint pattern** had **12 to 44 times** more verified violations.」

### papers.toml·q072에만 있는 것 (상세 URL 미확인)

- 평균 **리프트 8.48**.
- 26세대 이상에서 위반율 **44배**.
- Polars + FP-Growth, 민원 이전 시간창 이중 검증.
- 공개 코드: 홈·GitHub 검색에서 **확인 못 함**.

**한 줄 이야기 초안:** 「민원 여섯 가지가 한 건물에 겹치면, 신고가 시작되기 전부터 위반이 수십 배였다.」

**그림 아이디어:** 6유형 벤 다이어그램/연관규칙 네트워크 + 「이전 1년 위반율」 막대.

**우리 재현과 이음:** q072 — 6유형 이상 건물 세대당 이전 위반 0.68 vs 1유형 0.14(**약 5배**). ikrar 12–44배보다 작음(기간·「건물별 첫 민원 이전 창」 정의 차이).

---

## 추가 후보 5편 (청중이 놀랄 만한 311·민원 연구)

명세: 지정 5편 **외**에 난방·소음·쥐·홍수·젠트리피케이션·정치 등.

### C1. BayFlood — 홍수 과소신고 (코넬테크)

- papers.toml `[bayflood_2025]`: 311 홍수 + FloodNet + 저류 모델. 고위험 Tract 거주 100만 중 **43만**이 홍수 민원 0건 Tract에. **113,738**명은 311·센서·모델 어디에도 없음.
- **상태:** `2차 정리`(papers.toml·구성 문서). 이 세션에서 arXiv 전문 **미확인**.
- **놀랄 포인트 / 반전 / 그림:** 「침수 위험 지도에 있는데 신고 0」; 히스패닉↑ → 신고↓; 위험 지도 vs 민원 0 Tract 겹침.
- **우리:** q100은 「1년 홍수 0건 Tract」만 — 센서 없어 안전 vs 미신고 불가.

### C2. URBAN — 점검 등급 vs 신고 확률 GNN (AAAI 2026)

- papers.toml `[urban_2025]`: 311 961만 건(2021–23) + 식당·난방 점검. 잠재 위험과 신고 확률 **분리**.
- **상태:** `2차 정리`. 원문 미확인.
- **이음:** q039·q097은 결과문 대리 지표.

### C3. Minkoff (2016) — 신고 성향

- *Urban Affairs Review*: Tract 수준 311과 인구·건물. 민원=문제+**contacting propensity**.
- Liu 논문이 인용. **상태:** 서지 `원문 확인`(Liu references), 전문은 이번 세션 미열람.
- **놀랄 포인트:** 「민원 많은 동네 ≠ 더러운 동네」.

### C4. BuzzFeed / 젠트리피케이션·소음 (2018)

- https://www.buzzfeednews.com/article/lamvo/gentrification-complaints-311-new-york — **원문 확인**.
- 젠트리파이 Tract에서 삶의 질 민원↑. 한 블록 3년 3,000건.
- papers.toml `[gentrification_noise]`의 14% IRR 등은 johnpospisil 분석과 묶여 있음 — **학술 회귀 숫자는 추가 확인 필요**.

### C5. Corinth & Finley (AEI 2017) — 노숙 신고 출동

- papers.toml: 중위소득 상위 10% 지역 출동이 하위보다 **33% 빠름**. 일반 대응 속도 통제 시 격차↓ → 「의도적 편파」보다 여력 차이.
- **상태:** `2차 정리`. 전문 미확인.
- **반전:** 「부자 동네 우대」처럼 보여도 통제하면 줄어든다.

### (여분) SONYC — 센서 vs 311 소음

- NYU CUSP, *Communications of the ACM*. 센서 소음과 311 상관.
- **상태:** papers.toml 요약. https://wp.nyu.edu/sonyc/

---

## Claude 확인 필요

- ikrar 상세 글·6유형 목록·리프트 8.48·공개 코드 URL.
- Kontokosta 2021 SCS 전문(캔자스) vs 2017(NYC) — 발표 슬라이드에서 한 카드로 섞지 말 것.
- BayFlood·URBAN·Corinth 원문 DOI/arXiv.
- 감사관 2025 표의 HSP 「과거 63%」 vs 2023 초판 본문 「54%」 — 재집계 설명 한 줄.
- Liu 「3배」를 「부자 vs 가난」으로 단순화하지 말 것(원문은 공간 FE·사회경제 상관).
