"""서울판 Ramphal: 서울시 소음·진동관리 연차보고서(2016~2025)의 자치구별 소음 민원을 모은다.

자료: 서울시 환경 누리집 「소음·진동관리 연차보고서」 엑셀(해마다 1개, local_data/korea/)
시트: 「분야별 민원현황」(공장·교통·생활, 생활은 확성기·사업장·공사장·이동소음·층간소음 등)
결과: questions/replicate/out/seoul_noise/01_district_year_type.csv
실행: 저장소 루트에서 py -3 questions/replicate/seoul_noise.py
"""
import io
import zipfile
from pathlib import Path

import openpyxl
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "local_data" / "korea"
OUT = ROOT / "questions" / "replicate" / "out" / "seoul_noise"

GU = ["종로구", "중구", "용산구", "성동구", "광진구", "동대문구", "중랑구", "성북구", "강북구", "도봉구",
      "노원구", "은평구", "서대문구", "마포구", "양천구", "강서구", "구로구", "금천구", "영등포구", "동작구",
      "관악구", "서초구", "강남구", "송파구", "강동구"]
KEYS = {"공사장": "공사장", "사업장": "사업장", "확성기": "확성기", "이동소음": "이동소음",
        "층간소음": "층간소음", "교통": "교통"}


def norm(s):
    return "" if s is None else str(s).replace(" ", "").replace("\n", "")


def load(path):
    try:
        return openpyxl.load_workbook(path, read_only=True, data_only=True)
    except TypeError:  # 2016년 파일은 서식 정보가 깨져 있다. 서식만 뺀 사본으로 읽는다(값은 그대로).
        buf = io.BytesIO()
        with zipfile.ZipFile(path) as zin, zipfile.ZipFile(buf, "w") as zout:
            for item in zin.infolist():
                if item.filename != "xl/styles.xml":
                    zout.writestr(item, zin.read(item.filename))
        return openpyxl.load_workbook(buf, read_only=True, data_only=True)


def parse(year):
    wb = load(SRC / f"seoul_noise_report_{year}.xlsx")
    ws = next(w for w in wb.worksheets if "분야별" in w.title.replace(" ", ""))
    rows = [list(r) for r in ws.iter_rows(values_only=True)]
    # 머리글: '공사장'이 있는 줄과 그 윗줄(공장·교통·생활)
    h = next(i for i, r in enumerate(rows) if any("공사장" in norm(c) for c in r))
    sub, top = [norm(c) for c in rows[h]], [norm(c) for c in rows[h - 1]]
    col = {}
    for name, key in KEYS.items():
        for j, c in enumerate(sub):
            if key in c and name not in col:
                col[name] = j
        if name not in col:
            for j, c in enumerate(top):
                if c.startswith(key):
                    col[name] = j
                    break
    tot = next(j for j, c in enumerate(top) if c in ("총계", "계", "합계"))
    if tot == 0:  # 2021~ 양식: 첫 칸이 '구분', 둘째 칸이 '총계'
        tot = next(j for j, c in enumerate(top) if j > 0 and c in ("총계", "계", "합계"))
    out = []
    for r in rows[h + 1:]:
        # 자치구 이름이 첫 칸(2021~) 또는 둘째 칸(~2020)에 있다. 옛 양식은 그 옆 칸에 연도가 있고
        # 한 자치구에 여러 해가 줄지어 나오므로, 보고서 연도 줄만 쓴다.
        g = next((j for j in (0, 1) if norm(r[j]) in GU), None)
        if g is None:
            continue
        # 연도 칸은 머리글 윗줄의 그 자리가 비어 있을 때만 있다(2020년 종로구 총계 2,016건을 연도로 착각하지 않게).
        has_year = top[g + 1] == ""
        if has_year and r[g + 1] != year:
            continue
        gu = norm(r[g])
        if True:
            rec = {"연도": year, "자치구": gu, "소음진동 민원": r[tot]}
            rec.update({k: r[j] for k, j in col.items()})
            out.append(rec)
    return out


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame([x for y in range(2016, 2026) for x in parse(y)])
    num = df.columns.drop(["연도", "자치구"])
    df[num] = df[num].apply(pd.to_numeric, errors="coerce").fillna(0).astype(int)
    df.to_csv(OUT / "01_district_year_type.csv", index=False, encoding="utf-8-sig")
    print(df.groupby("연도")[list(num)].sum().to_string())
    assert (df.groupby("연도").size() == 25).all()

    # 자치구 소득: 국세청 국세통계포털 4-2-15 시·군·구별 근로소득 연말정산(주소지), 2024년 귀속 1인당 평균 총급여(만 원)
    # (복덕빵 정리표에서 옮김. 2019년 귀속이 아니라 2024년 귀속이다. 순위만 쓴다.)
    pay = pd.read_csv(Path(__file__).with_name("seoul_gu_salary_2024.csv"))
    pay["소득순위"] = pay["평균총급여_만원"].rank(ascending=False).astype(int)
    # 25개 구를 4묶음: 하위 6(Q1) / 6 / 7 / 상위 6(Q4)
    pay["분위"] = pd.cut(pay["소득순위"], [0, 6, 12, 19, 25], labels=["Q4(고소득)", "Q3", "Q2", "Q1(저소득)"])
    pay.to_csv(OUT / "02_gu_income_group.csv", index=False, encoding="utf-8-sig")
    d = df.merge(pay, on="자치구", validate="many_to_one")
    d["공사장 외 생활"] = d["사업장"] + d["확성기"] + d["이동소음"] + d["층간소음"]

    order = ["Q1(저소득)", "Q2", "Q3", "Q4(고소득)"]
    rows = []
    for col in ["소음진동 민원", "공사장", "공사장 외 생활"]:
        t = d.pivot_table(index="연도", columns="분위", values=col, aggfunc="sum", observed=True)[order]
        g = t.loc[2020] / t.loc[2019] - 1
        base = (t.pct_change().loc[2017:2019]).mean()
        for q in order:
            rows.append({"항목": col, "분위": q, "2019": int(t.loc[2019, q]), "2020": int(t.loc[2020, q]),
                         "2019→2020 증가율(%)": round(100 * g[q], 1),
                         "2017~2019 평년 증가율 평균(%)": round(100 * base[q], 1),
                         "2025 ÷ 2019": round(t.loc[2025, q] / t.loc[2019, q], 2)})
        t.to_csv(OUT / f"03_year_by_group_{col.replace(' ', '_')}.csv", encoding="utf-8-sig")
    res = pd.DataFrame(rows)
    res.to_csv(OUT / "04_growth_2019_2020.csv", index=False, encoding="utf-8-sig")
    print(res.to_string())

    # 25개 구: 소득 순위와 2019→2020 증가율의 순위 상관(스피어만)
    w = d.pivot_table(index="자치구", columns="연도", values=["소음진동 민원", "공사장 외 생활"], aggfunc="sum")
    sp = []
    for col in ["소음진동 민원", "공사장 외 생활"]:
        gr = (w[(col, 2020)] / w[(col, 2019)] - 1).rename("증가율")
        z = pay.set_index("자치구").join(gr)
        sp.append({"항목": col, "스피어만(평균총급여, 증가율)": round(z["평균총급여_만원"].corr(z["증가율"], method="spearman"), 3)})
    share = d.groupby("연도")[["공사장", "소음진동 민원"]].sum()
    sp.append({"항목": "공사장 몫 2016~2025", "스피어만(평균총급여, 증가율)":
               f"{(share['공사장'] / share['소음진동 민원']).min():.1%} ~ {(share['공사장'] / share['소음진동 민원']).max():.1%}"})
    pd.DataFrame(sp).to_csv(OUT / "05_rank_correlation.csv", index=False, encoding="utf-8-sig")
    print(pd.DataFrame(sp).to_string())
    print(df.groupby("연도")["소음진동 민원"].sum().to_string())
