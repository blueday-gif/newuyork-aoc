"""최종 발표 3쪽 — 한국 데이터의 장벽."""
import altair as alt
import pandas as pd
import streamlit as st

from components import final_ui as ui

ui.inject_css()
ui.alt_theme()
c = ui.content()["p3"]
ui.hero(c["step"], c["nav"], c["title"], c["lead"])
ui.step_progress(3)

ui.section("앞선 것")
scols = st.columns(len(c["strengths"]))
for col, s in zip(scols, c["strengths"]):
    with col:
        ui.stat_card(
            s["title"],
            s["value"],
            s["text"],
            tone="teal",
            source="출처 열기",
            url=s.get("url", ""),
        )

ui.section("막힌 것")
bcols = st.columns(len(c["barriers"]))
for col, b in zip(bcols, c["barriers"]):
    with col:
        ui.stat_card(b["title"], "", b["text"], tone="rose")

ui.section("서울판 Ramphal: 같은 방법, 반대 방향")
growth = ui.load_csv("seoul_noise_growth.csv")
total = ui.load_csv("seoul_noise_total.csv")
q_order = ["Q1(저소득)", "Q2", "Q3", "Q4(고소득)"]
# 이 차트만: Q1 주황, Q4 남색, Q2·Q3 옅은 회색.
SEOUL_Q_COLORS = [ui.PALETTE["orange"], "#d5dae3", "#d5dae3", ui.PALETTE["navy"]]
item_order = ["소음진동 민원", "공사장", "공사장 외 생활"]

left, right = st.columns([1.4, 1])
with left:
    growth = growth.copy()
    growth["label_pct"] = growth["growth_pct"].map(lambda v: f"{v:.1f}%")
    gchart = (
        alt.Chart(growth)
        .mark_bar(cornerRadiusEnd=2)
        .encode(
            x=alt.X(
                "item:N",
                title=None,
                sort=item_order,
                axis=alt.Axis(labelAngle=0, labelLimit=160),
            ),
            xOffset=alt.XOffset("group:N", sort=q_order),
            y=alt.Y("growth_pct:Q", title="2019→2020 증가율 (%)"),
            color=alt.Color(
                "group:N",
                scale=alt.Scale(domain=q_order, range=SEOUL_Q_COLORS),
                title="분위",
            ),
            tooltip=[
                alt.Tooltip("item:N", title="항목"),
                alt.Tooltip("group:N", title="분위"),
                alt.Tooltip("growth_pct:Q", format=".1f", title="증가율(%)"),
            ],
        )
        .properties(height=320)
    )
    glabels = (
        alt.Chart(growth)
        .mark_text(dy=-8, fontSize=10, fontWeight="bold")
        .encode(
            x=alt.X("item:N", sort=item_order),
            xOffset=alt.XOffset("group:N", sort=q_order),
            y="growth_pct:Q",
            text="label_pct:N",
            color=alt.value(ui.PALETTE["ink"]),
        )
    )
    st.altair_chart(gchart + glabels, use_container_width=True)

with right:
    st.markdown("**구청 소음 민원 중 공사장 몫**")
    total = total.copy()
    total["pct"] = total["construction_share"] * 100
    line = (
        alt.Chart(total)
        .mark_line(point=True, color=ui.PALETTE["orange"], strokeWidth=2.5)
        .encode(
            x=alt.X("year:O", title="연도", axis=alt.Axis(labelAngle=0)),
            y=alt.Y(
                "pct:Q",
                title="%",
                scale=alt.Scale(domain=[70, 90], zero=False),
                axis=alt.Axis(format=".0f"),
            ),
            tooltip=[
                alt.Tooltip("year:O", title="연도"),
                alt.Tooltip("pct:Q", format=".1f", title="%"),
                alt.Tooltip("construction:Q", title="공사장", format=","),
                alt.Tooltip("total:Q", title="전체", format=","),
            ],
        )
        .properties(height=300)
    )
    band = (
        alt.Chart(pd.DataFrame({"y": [75], "y2": [85]}))
        .mark_rect(opacity=0.08, color=ui.PALETTE["orange"])
        .encode(y="y:Q", y2="y2:Q")
    )
    st.altair_chart(band + line, use_container_width=True)

floor = c["floor"]
ui.section(floor["title"], floor["text"])
floor_df = ui.load_csv("korea_floor_noise.csv").copy()
years = list(range(2012, 2025))
full = pd.DataFrame({"year": years}).merge(
    floor_df[["year", "count", "source"]], on="year", how="left"
)
full["is_2020"] = full["year"].astype(int).eq(2020)
full["missing"] = full["count"].isna()
present = full[~full["missing"]].copy()
missing = full[full["missing"]].copy()
missing["y"] = 8000
missing["label"] = "자료 없음"

floor_chart = (
    alt.Chart(present)
    .mark_bar(cornerRadiusEnd=3)
    .encode(
        x=alt.X(
            "year:O",
            title="연도",
            sort=years,
            axis=alt.Axis(labelAngle=0),
        ),
        y=alt.Y("count:Q", title="접수 건수"),
        color=alt.condition(
            "datum.is_2020",
            alt.value(ui.PALETTE["orange"]),
            alt.value(ui.PALETTE["blue"]),
        ),
        tooltip=[
            alt.Tooltip("year:O", title="연도"),
            alt.Tooltip("count:Q", format=",", title="건수"),
            alt.Tooltip("source:N", title="출처"),
        ],
    )
    .properties(height=300)
)
floor_labels = (
    alt.Chart(present)
    .mark_text(dy=-8, fontSize=11)
    .encode(
        x=alt.X("year:O", sort=years),
        y="count:Q",
        text=alt.Text("count:Q", format=","),
        color=alt.value(ui.PALETTE["ink"]),
    )
)
# 2013~2015 공백: 회색 점선 표시 + 「자료 없음」.
gap_rules = (
    alt.Chart(missing[["year", "y", "label"]])
    .mark_bar(color="#eef2f7", stroke="#9aa7b8", strokeDash=[5, 4], strokeWidth=1.2)
    .encode(
        x=alt.X("year:O", sort=years),
        y=alt.Y("y:Q"),
        tooltip=[alt.Tooltip("year:O", title="연도"), alt.Tooltip("label:N", title="상태")],
    )
)
gap_text = (
    alt.Chart(missing[["year", "y", "label"]])
    .mark_text(dy=-6, fontSize=10, color="#9aa7b8", angle=270)
    .encode(
        x=alt.X("year:O", sort=years),
        y="y:Q",
        text="label:N",
    )
)
st.altair_chart(
    floor_chart + floor_labels + gap_rules + gap_text,
    use_container_width=True,
)
st.caption(ui.md(floor["note"]))

ui.section("뉴욕 311 vs 한국")
ui.compare_table(["", "뉴욕 311", "한국"], c["compare"]["rows"])

ui.pager("app_pages/final_2.py", "app_pages/final_4.py")
