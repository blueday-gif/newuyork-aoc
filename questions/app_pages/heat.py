"""난방 민원과 열 센서 프로그램: Comptroller(2025) 'Turn Up the Heat' 재현.

결과 CSV는 replicate/out/turn_up_the_heat/ 에서 읽는다(계산은 replicate/turn_up_the_heat/ 에서 로컬로 돌린다).
"""
from pathlib import Path

import pandas as pd
import streamlit as st

OUT = Path(__file__).resolve().parents[1] / "replicate" / "out" / "turn_up_the_heat"


@st.cache_data
def table(name: str) -> pd.DataFrame:
    return pd.read_csv(OUT / name, encoding="utf-8-sig")


season = table("season_summary.csv")
ba = table("intervention_before_after.csv")
did = table("heat_sensor_did.csv")
persist = table("persistent_buildings_7yr.csv")

st.title("난방 민원과 열 센서 프로그램")
st.caption("Comptroller(2025) 'Turn Up the Heat' 보고서를 공개 HPD 자료(2017-18 – 2023-24 난방 시즌)로 재현했다.")

st.markdown(
    "**난방 민원은 늘었고, 위반 전환율도 올랐다.** 2017–2021년 평균 175,235건이던 난방 민원은 "
    "2022–2023년 평균 205,543건(+17.3%)이 됐다. 같은 기간 민원 1건당 위반 기록 비율은 2023년 4.45%로 "
    "2017년 2.48%의 두 배 가까이 됐다."
)

with st.container(horizontal=True):
    st.metric("2017–2021 평균 민원", f"{season[season.season <= 2021].complaints.mean():,.0f}건", border=True)
    st.metric("2022–2023 평균 민원", f"{season[season.season >= 2022].complaints.mean():,.0f}건", border=True,
              help="2017–2021 평균 대비 +17.3%")
    st.metric("2023 전환율(위반 ÷ 민원)", f"{season.set_index('season').loc[2023, 'conv_rate_pct']:.2f}%", border=True,
              help="2017 2.48%")

st.subheader("시즌별 민원과 위반", divider="gray")
st.dataframe(season, hide_index=True, column_config={
    "complaints": st.column_config.NumberColumn("민원", format="localized"),
    "problems": st.column_config.NumberColumn("문제 행", format="localized"),
    "buildings_with_comp": st.column_config.NumberColumn("민원 건물 수", format="localized"),
    "violations": st.column_config.NumberColumn("위반", format="localized"),
    "litigations": st.column_config.NumberColumn("소송", format="localized"),
    "erp_orders": st.column_config.NumberColumn("수리 명령", format="localized"),
    "conv_rate_pct": st.column_config.NumberColumn("전환율(%)", format="%.2f"),
})

st.subheader("열 센서 프로그램: 같은 민원 수준의 건물과 비교", divider="gray")
st.markdown(
    "2020년·2022년에 센서를 단 건물(각 50곳)을, 센서가 없고 이전 민원 수준이 가장 비슷한 건물(1:1)과 비교했다. "
    "**DiD 순효과**는 센서 건물의 감소폭에서 대조군의 감소폭을 뺀 값이다."
)
st.dataframe(did, hide_index=True, column_config={
    "did_net_effect_pctp": st.column_config.NumberColumn("DiD 순효과(%p)", format="%.1f"),
    "treated_change_pct": st.column_config.NumberColumn("센서 건물 변화(%)", format="%.1f"),
    "control_change_pct": st.column_config.NumberColumn("대조군 변화(%)", format="%.1f"),
})

st.subheader("단순 전후 비교(보고서 방식)", divider="gray")
st.dataframe(ba, hide_index=True, column_config={
    "mean_change_pct": st.column_config.NumberColumn("평균 변화(%)", format="%.1f"),
    "n_bldg_seasons": st.column_config.NumberColumn("건물·시즌 수", format="localized"),
})
st.warning(
    "**단순 전후 비교는 과대평가될 수 있다.** 민원이 많았던 건물을 골라 비교하면, 다음 해에 평균으로 돌아가는 "
    "현상만으로도 줄어 보인다(평균 회귀). 열 센서 결과는 대조군을 두었으므로 이 문제가 덜하지만, 대조군도 "
    "민원 수준만 맞췄고 건물 나이·자치구는 맞추지 않았다.",
    icon=":material/warning:",
)

st.subheader("오래 반복된 민원 건물", divider="gray")
n5 = 1277
n7 = len(persist)
n0 = int((~persist["any_intervention"].astype(bool)).sum())
st.markdown(
    f"2017–2021년 5년 연속 민원이 5건을 넘은 건물 {n5:,}곳 중 2022–2023년에도 넘은 곳은 **{n7:,}곳**({n7 / n5:.1%})이다. "
    f"이 중 HPD 조치(위반·소송·수리 명령·센서)가 한 번도 없었던 곳은 **{n0:,}곳**({n0 / n7:.1%})이다."
)

st.subheader("한계", divider="gray")
st.markdown(
    "- 2024·2025년 센서 집단은 보고서 재현 범위에서 뺐다. 2020·2022년 집단만 봤다.\n"
    "- 민원·위반·소송·수리 명령은 서로 다른 HPD 공개 자료이고, 건물 ID로 연결했다.\n"
    "- 원 보고서의 수치와는 직접 대조하지 않았다.\n"
    "- 인과 효과를 단정하지 않는다. 대조군은 민원 수준만 맞춘 것이다."
)
