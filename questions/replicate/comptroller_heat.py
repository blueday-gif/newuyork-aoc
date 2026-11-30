"""감사관 「Turn Up the Heat」(2025) 재현 + 1번 발표 액션 1 목록의 여러 시즌 검증.

실행: 저장소 루트에서 py -3 questions/replicate/comptroller_heat.py
자료: NY311_EXT(기본 local_data/ny311/external, G 드라이브 사본)의 heat_311_history.parquet, hpd_heat_violations_history.parquet,
      pluto.parquet, hsp_buildings.csv (받기: questions/replicate/comptroller_heat_fetch.py)

액션 1 목록(직전 1년 난방 신고일 상위 1,000필지)을 여러 시즌에 걸쳐 다시 맞춰 본다.

시즌 s = s년 10월 1일 ~ s+1년 5월 31일. 목록은 s년 9월 30일까지 1년 자료로 만든다.
- 신고일: 같은 필지(BBL)·같은 날짜의 난방·온수 신고는 하루로 센다.
- 잡은 비율: 그 시즌 전체 신고일(필지-날짜) 중 목록 필지의 몫, 그 시즌 HPD 난방·온수 위반 중 목록 필지의 몫
- 비교: 무작위 1,000곳(직전 1년 신고가 1건 이상 있던 필지 중, 50번 평균), 세대 수 많은 순 1,000곳(PLUTO)
결과: outputs/tables/ext_heat_multiseason.csv, ext_heat_persistence.csv
"""
import os
from pathlib import Path

import numpy as np
import pandas as pd

# 기본은 G 드라이브 안의 사본(집·회사 PC 공통). 환경 변수 NY311_EXT가 있으면 그것을 쓴다.
EXT = Path(os.environ.get("NY311_EXT", Path(__file__).resolve().parents[2] / "local_data" / "ny311" / "external"))
OUT = Path(__file__).resolve().parent / "out" / "comptroller_heat"
N, SEED, DRAWS = 1000, 42, 50


def clean_bbl(s):
    s = s.astype(str).str.replace(r"\.0$", "", regex=True).str.strip()
    return s.where(s.str.fullmatch(r"[1-5]\d{9}") & ~s.str.endswith("0000000000"))


c = pd.read_parquet(EXT / "heat_311_history.parquet", columns=["created_date", "bbl"])
c["bbl"] = clean_bbl(c["bbl"])
c["day"] = pd.to_datetime(c["created_date"]).dt.normalize()
total_rows, no_bbl = len(c), int(c["bbl"].isna().sum())
days = c.dropna(subset=["bbl"]).drop_duplicates(["bbl", "day"])[["bbl", "day"]]

v = pd.read_parquet(EXT / "hpd_heat_violations_history.parquet", columns=["bbl", "inspectiondate"])
v["bbl"] = clean_bbl(v["bbl"])
v["day"] = pd.to_datetime(v["inspectiondate"], errors="coerce")
v = v.dropna(subset=["bbl", "day"])

pluto = pd.read_parquet(EXT / "pluto.parquet", columns=["bbl", "unitsres"])
pluto["bbl"] = clean_bbl(pluto["bbl"])
pluto["unitsres"] = pd.to_numeric(pluto["unitsres"], errors="coerce")
big = set(pluto.dropna().nlargest(N, "unitsres")["bbl"])

rng = np.random.default_rng(SEED)
rows, lists = [], {}
for y in range(2020, 2026):
    prior = days[(days.day >= f"{y-1}-10-01") & (days.day <= f"{y}-09-30")]
    season = days[(days.day >= f"{y}-10-01") & (days.day <= f"{y+1}-05-31")]
    sv = v[(v.day >= f"{y}-10-01") & (v.day <= f"{y+1}-05-31")]
    cnt = prior.groupby("bbl").size().sort_values(ascending=False, kind="stable")
    top = set(cnt.index[:N])
    lists[y] = top
    pool = cnt.index.to_numpy()

    def share(sel):
        return season.bbl.isin(sel).mean(), sv.bbl.isin(sel).mean()

    t_day, t_vio = share(top)
    r = [share(set(rng.choice(pool, N, replace=False))) for _ in range(DRAWS)]
    b_day, b_vio = share(big)
    rows.append({
        "시즌": f"{y}-{str(y+1)[2:]}", "목록 기준일": f"{y}-09-30",
        "직전1년 신고 필지": len(pool), "시즌 신고일(필지-날짜)": len(season), "시즌 위반": len(sv),
        "목록 신고일 몫": t_day, "목록 위반 몫": t_vio,
        "무작위 신고일 몫": np.mean([a for a, _ in r]), "무작위 위반 몫": np.mean([b for _, b in r]),
        "세대수순 신고일 몫": b_day, "세대수순 위반 몫": b_vio,
        "목록 1위 필지 직전 신고일": int(cnt.iloc[0]), "목록 1000위 직전 신고일": int(cnt.iloc[N - 1]),
    })

res = pd.DataFrame(rows)
res["무작위 대비 배수"] = res["목록 신고일 몫"] / res["무작위 신고일 몫"]
OUT.mkdir(parents=True, exist_ok=True)
res.to_csv(OUT / "ext_heat_multiseason.csv", index=False, encoding="utf-8-sig")

# 목록이 해마다 얼마나 겹치나
years = sorted(lists)
pers = [{"시즌": f"{y}-{str(y+1)[2:]}", "전 시즌 목록과 겹침": len(lists[y] & lists[y - 1]) / N}
        for y in years[1:]]
always = set.intersection(*lists.values())
k_of = pd.Series([b for s in lists.values() for b in s]).value_counts()
pers.append({"시즌": "6시즌 모두 목록", "전 시즌 목록과 겹침": len(always)})
pers.append({"시즌": "3시즌 이상 목록", "전 시즌 목록과 겹침": int((k_of >= 3).sum())})
pers.append({"시즌": "한 번이라도 목록", "전 시즌 목록과 겹침": len(k_of)})
pd.DataFrame(pers).to_csv(OUT / "ext_heat_persistence.csv", index=False, encoding="utf-8-sig")

# 아무 조치 없이도 상위 필지 신고가 줄어드는가(평균으로의 회귀): 목록 필지의 직전 1년 vs 다음 1년 신고일
def year_days(y0):  # y0-10-01 ~ y0+1-09-30
    d = days[(days.day >= f"{y0}-10-01") & (days.day <= f"{y0+1}-09-30")]
    return d.groupby("bbl").size()


hsp = pd.read_csv(EXT / "hsp_buildings.csv", dtype=str)
hsp["bbl"] = clean_bbl(hsp["bbl"])
hsp["start"] = pd.to_datetime(hsp["program_start_date"]).dt.year
hsp_all = set(hsp["bbl"].dropna())

rtm = []
for y in years:
    if y + 1 > 2026 or pd.Timestamp(f"{y+1}-09-30") > days.day.max() + pd.Timedelta(days=31):
        continue
    before, after = year_days(y - 1), year_days(y)
    sel = sorted(lists[y] - hsp_all)
    b, a = before.reindex(sel).fillna(0), after.reindex(sel).fillna(0)
    rtm.append({"구분": f"목록(HSP 제외) {y}", "필지": len(sel), "직전 1년 평균 신고일": b.mean(),
                "다음 1년 평균 신고일": a.mean(), "변화율": a.mean() / b.mean() - 1})
# HSP 시작 연도별: 시작 전 1년(전년 10월~당해 9월) vs 시작 뒤 1년
for c, g in hsp.dropna(subset=["bbl"]).groupby("start"):
    if c + 1 > 2026:
        continue
    before, after = year_days(c - 1), year_days(c)
    sel = sorted(set(g["bbl"]))
    b, a = before.reindex(sel).fillna(0), after.reindex(sel).fillna(0)
    rtm.append({"구분": f"HSP {c}년 7월 시작", "필지": len(sel), "직전 1년 평균 신고일": b.mean(),
                "다음 1년 평균 신고일": a.mean(), "변화율": a.mean() / b.mean() - 1})
rtm = pd.DataFrame(rtm)
rtm.to_csv(OUT / "ext_heat_regression_to_mean.csv", index=False, encoding="utf-8-sig")
print(rtm.round(3).to_string())
ov = [{"시즌": f"{y}-{str(y+1)[2:]}", "목록 중 HSP 필지": len(lists[y] & hsp_all)} for y in years]
print(pd.DataFrame(ov).to_string(), "HSP 전체", len(hsp_all))

pd.DataFrame([{"기준": "BBL 없음·형식 오류 제외", "건수": no_bbl, "전체": total_rows}]).to_csv(
    OUT / "ext_heat_exclusion_log.csv", index=False, encoding="utf-8-sig")

# 감사관 정의 재현: 시즌(10/1~5/31)마다 난방 신고 5건 초과(건수 기준)
c2 = pd.read_parquet(EXT / "heat_311_history.parquet", columns=["created_date", "bbl"])
c2["bbl"] = clean_bbl(c2["bbl"])
dt = pd.to_datetime(c2["created_date"])
c2 = c2[dt.dt.month.isin([10, 11, 12, 1, 2, 3, 4, 5])].dropna(subset=["bbl"])
dt = pd.to_datetime(c2["created_date"])
c2["시즌"] = dt.dt.year.where(dt.dt.month >= 10, dt.dt.year - 1)
tab = c2.groupby(["bbl", "시즌"]).size().unstack(fill_value=0)
first5 = (tab[[2019, 2020, 2021, 2022, 2023]] > 5).all(axis=1)
next2 = (tab.loc[first5, [2024, 2025]] > 5).all(axis=1)
chronic = pd.DataFrame([
    {"구분": "2019-20~2023-24 다섯 시즌 모두 5건 초과", "건물(필지)": int(first5.sum())},
    {"구분": "그중 2024-25·2025-26에도 5건 초과(7시즌)", "건물(필지)": int(next2.sum())},
    {"구분": "남은 비율", "건물(필지)": round(float(next2.mean()), 3)},
    {"구분": "(감사관) 2017~21 다섯 시즌 → 2022~24에도", "건물(필지)": "1,283 → 901 (70%)"},
])
chronic.to_csv(OUT / "ext_heat_chronic.csv", index=False, encoding="utf-8-sig")
print(chronic.to_string())

pd.set_option("display.width", 250)
print(res.round(3).to_string())
print(pd.DataFrame(pers).to_string())
print("excluded", no_bbl, "of", total_rows)
