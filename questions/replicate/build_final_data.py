"""「최종 발표」 페이지가 읽는 화면용 자료를 만든다(questions/data/final/).

앱은 이 폴더의 작은 CSV·GeoJSON만 읽는다. 원본 311·외부 자료는 읽지 않는다.
실행: 저장소 루트에서 py -3 questions/replicate/build_final_data.py
입력
- questions/replicate/out/{comptroller_heat, ramphal_long, seoul_noise}/ (각 재현 스크립트의 결과)
- 강동구 앱 자료 사본 local_data/gangdong-spatial-welfare/data/processed (원본 github.com/blueday-gif/gangdong-spatial-welfare): 행정동 경계, 망월천, 시설 좌표
- 신동윤(2023) 원문 Table 2·3·4·5와 본문 숫자(아래에 그대로 적음)
- 층간소음 이웃사이센터 연도별 접수(보도 인용, 출처 열에 적음)
"""
import json
import os
from pathlib import Path

import pandas as pd

QDIR = Path(__file__).resolve().parents[1]
OUT_R = QDIR / "replicate" / "out"
DST = QDIR / "data" / "final"
# 강동구 앱 자료의 G 드라이브 사본(local_data/gangdong-spatial-welfare). 환경 변수 GANGDONG_DIR로 바꿀 수 있다.
GANGDONG = Path(os.environ.get("GANGDONG_DIR", QDIR.parent / "local_data" / "gangdong-spatial-welfare")) / "data" / "processed"


def save(df: pd.DataFrame, name: str) -> None:
    df.to_csv(DST / name, index=False, encoding="utf-8")
    print(f"{name}: {len(df)}행")


def heat() -> None:
    s = pd.read_csv(OUT_R / "comptroller_heat" / "ext_heat_multiseason.csv", encoding="utf-8-sig")
    save(pd.DataFrame({
        "season": s["시즌"],
        "list_cutoff": s["목록 기준일"],
        "season_days": s["시즌 신고일(필지-날짜)"],
        "season_violations": s["시즌 위반"],
        "list_share_days": s["목록 신고일 몫"].round(4),
        "list_share_violations": s["목록 위반 몫"].round(4),
        "random_share_days": s["무작위 신고일 몫"].round(4),
        "random_share_violations": s["무작위 위반 몫"].round(4),
        "units_share_days": s["세대수순 신고일 몫"].round(4),
        "units_share_violations": s["세대수순 위반 몫"].round(4),
        "times_random": s["무작위 대비 배수"].round(2),
    }), "heat_seasons.csv")

    r = pd.read_csv(OUT_R / "comptroller_heat" / "ext_heat_regression_to_mean.csv", encoding="utf-8-sig")
    grp = r["구분"].str.startswith("HSP").map({True: "센서(HSP) 건물", False: "센서 없는 상위 1,000곳"})
    year = r["구분"].str.extract(r"(\d{4})")[0].astype(int)
    save(pd.DataFrame({
        "group": grp, "year": year, "parcels": r["필지"],
        "before_days": r["직전 1년 평균 신고일"].round(1),
        "after_days": r["다음 1년 평균 신고일"].round(1),
        "change": r["변화율"].round(4),
    }), "heat_rtm.csv")

    p = pd.read_csv(OUT_R / "comptroller_heat" / "ext_heat_persistence.csv", encoding="utf-8-sig")
    save(p.rename(columns={"시즌": "item", "전 시즌 목록과 겹침": "value"}), "heat_persistence.csv")

    c = pd.read_csv(OUT_R / "comptroller_heat" / "ext_heat_chronic.csv", encoding="utf-8-sig")
    save(c.rename(columns={"구분": "item", "건물(필지)": "value"}), "heat_chronic.csv")


def ramphal() -> None:
    d = pd.read_csv(OUT_R / "ramphal_long" / "03_july_by_year_main.csv", header=[0, 1], index_col=0,
                    encoding="utf-8-sig")
    lvl = d["7월 10만 명당"]
    lvl = lvl[lvl.index.astype(str).str.fullmatch(r"\d{4}")].astype(float)
    lvl.index = lvl.index.astype(int)
    long = lvl.reset_index().melt(id_vars=lvl.index.name or "index", var_name="quartile", value_name="per100k")
    long = long.rename(columns={long.columns[0]: "year"})
    save(long.round(1), "ramphal_july_by_year.csv")
    gap = (lvl["Q1(저소득)"] / lvl["Q4(고소득)"]).round(2).rename("gap").reset_index()
    gap.columns = ["year", "gap"]
    save(gap, "ramphal_gap_by_year.csv")
    g = pd.read_csv(OUT_R / "ramphal_long" / "05_growth_2019_2020_main.csv", encoding="utf-8-sig")
    save(pd.DataFrame({
        "quartile": g["분위"], "july2019": g["7월 2019 (10만 명당)"], "july2020": g["7월 2020 (10만 명당)"],
        "growth_pct": g["2019→2020 증가율(%)"], "base_growth_pct": g["2015~2019 평년 증가율 평균(%)"],
    }), "ramphal_growth.csv")


def seoul() -> None:
    frames = []
    for item, fname in [("전체 소음", "소음진동_민원"), ("공사장", "공사장"), ("공사장 외 생활", "공사장_외_생활")]:
        t = pd.read_csv(OUT_R / "seoul_noise" / f"03_year_by_group_{fname}.csv", encoding="utf-8-sig")
        t = t.melt(id_vars="연도", var_name="group", value_name="count")
        t["item"] = item
        frames.append(t.rename(columns={"연도": "year"}))
    save(pd.concat(frames, ignore_index=True), "seoul_noise_by_group.csv")
    g = pd.read_csv(OUT_R / "seoul_noise" / "04_growth_2019_2020.csv", encoding="utf-8-sig")
    save(g.rename(columns={"항목": "item", "분위": "group", "2019→2020 증가율(%)": "growth_pct",
                           "2017~2019 평년 증가율 평균(%)": "base_growth_pct", "2025 ÷ 2019": "ratio_2025_2019"}),
         "seoul_noise_growth.csv")
    d = pd.read_csv(OUT_R / "seoul_noise" / "01_district_year_type.csv", encoding="utf-8-sig")
    share = d.groupby("연도")[["공사장", "소음진동 민원"]].sum()
    save(pd.DataFrame({"year": share.index, "total": share["소음진동 민원"].values,
                       "construction": share["공사장"].values,
                       "construction_share": (share["공사장"] / share["소음진동 민원"]).round(4).values}),
         "seoul_noise_total.csv")


def korea_floor_noise() -> None:
    # 층간소음 이웃사이센터 접수(전화상담+현장진단). 보도 인용이라 출처를 함께 둔다.
    rows = [
        (2012, 10624, "아시아경제 2024-03-17 (2024 대비 2012 비교)"),
        (2016, 19495, "뉴스토마토"), (2017, 22849, "뉴스토마토"), (2018, 28231, "뉴스토마토"),
        (2019, 26257, "뉴스토마토·아시아경제"), (2020, 42250, "뉴스토마토"), (2021, 46596, "뉴스토마토"),
        (2022, 40393, "뉴스토마토"), (2023, 36435, "아시아경제"), (2024, 40060, "아시아경제"),
    ]
    save(pd.DataFrame(rows, columns=["year", "count", "source"]), "korea_floor_noise.csv")


def gangdong() -> None:
    gd = DST / "gangdong"
    gd.mkdir(exist_ok=True)
    # 신동윤(2023) 원문 표 그대로(빈도는 원문 값)
    kw = [("Table 2", "서울시 전체 민원(50,985건)", i + 1, k, e, n) for i, (k, e, n) in enumerate([
        ("공사", "Construction", 23416), ("입주", "Occupancy", 20269), ("신청", "Application", 20200),
        ("주택", "Housing", 17835), ("단지", "Complex", 16902), ("아파트", "Apartment", 15662),
        ("소득", "Income", 14901), ("확인", "Verification", 14299)])]
    kw += [("Table 4", "고덕·강일 민원(1,521건)", i + 1, k, e, n) for i, (k, e, n) in enumerate([
        ("아파트", "Apartment", 1669), ("입주", "Move-in", 1601), ("단지", "Complex", 1591),
        ("명칭", "Name", 1127), ("공사", "Construction", 949), ("민원", "Civil complaints", 781)])]
    save(pd.DataFrame(kw, columns=["table", "scope", "rank", "keyword", "keyword_en", "count"]),
         "gangdong/paper_keywords.csv")
    topics = [
        ("Table 3", "서울시 전체", 1, "하자 보수", "보수, 공사, 교체, 처리, 확인, 문제, 입주, 하자, 전화, 관리"),
        ("Table 3", "서울시 전체", 2, "입주 계약·대출", "입주, 계약, 보증금, 내용, 공사, 민원, 임대, 대출, 센터, 처리"),
        ("Table 3", "서울시 전체", 3, "청약·분양 신청 기준", "주택, 소득, 신청, 기준, 거주, 청약, 공급, 행복주택, 분양, 공고"),
        ("Table 3", "서울시 전체", 4, "(도배글로 왜곡, 해석 불가)", "아파트, 주민, 공사, 민원, 입주민, 관리, 단지, 사업, 사람, 주차"),
        ("Table 3", "서울시 전체", 5, "입주민 신고", "사진, 첨부, 신고, 단지, 설치, 도로, 촬영, 요청, 관련, 불편"),
        ("Table 5", "고덕·강일", 1, "아파트 명칭 변경 (새 토픽)", "명칭, 아파트, 입주, 단지, 예정자, 고덕, 사용, 변경, 강일, 브랜드"),
        ("Table 5", "고덕·강일", 2, "입주 계약", "강일, 아파트, 단지, 입주, 공사, 고덕, 계약, 민원, 관련, 요청"),
        ("Table 5", "고덕·강일", 3, "소득 기준 분양 문의", "고덕, 소득, 강일, 공사, 입주, 기준, 단지, 장기전, 분양, 설치"),
        ("Table 5", "고덕·강일", 4, "지역 전반(특정 주제로 해석 어려움)", "강일, 소음, 단지, 분양, 신청, 입주, 공사, 주택, 공급, 고덕"),
    ]
    save(pd.DataFrame(topics, columns=["table", "scope", "topic_no", "label", "keywords"]),
         "gangdong/paper_topics.csv")
    funnel = [("원천 수집", 82941, "서울시 통합 민원 2015~2020"), ("중복 제거", 50985, "같은 내용 민원 제거"),
              ("주소 결합", 14995, "민원인 주소가 있는 것만"), ("커뮤니티 시설 필터", 1503, "시설명 포함, 흡연·소음 등 불만 제외"),
              ("강동구", 21, "GIS로 본 강동구 커뮤니티 시설 민원")]
    f = pd.DataFrame(funnel, columns=["stage", "count", "note"])
    f["share"] = (f["count"] / f["count"].iloc[0]).round(5)
    save(f, "gangdong/funnel.csv")

    fac = pd.read_csv(GANGDONG / "facilities.csv", encoding="utf-8-sig")
    save(fac[["name", "category", "lat", "lon", "layer", "area", "note", "in_focus"]], "gangdong/facilities.csv")
    for src, dst in [("gangdong_dong.geojson", "dong.geojson"), ("mangwolcheon.geojson", "mangwolcheon.geojson")]:
        g = json.loads((GANGDONG / src).read_text(encoding="utf-8"))
        (gd / dst).write_text(json.dumps(g, ensure_ascii=False), encoding="utf-8")
        print(f"gangdong/{dst}: {len(g['features'])}개 도형")


if __name__ == "__main__":
    DST.mkdir(parents=True, exist_ok=True)
    heat()
    ramphal()
    seoul()
    korea_floor_noise()
    gangdong()
