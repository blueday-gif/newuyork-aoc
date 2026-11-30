"""최종 발표 4쪽 — 강동구: 글과 위치."""
import altair as alt
import pandas as pd
import streamlit as st

from components import final_ui as ui

ui.inject_css()
ui.alt_theme()
c = ui.content()["p4"]
ui.hero(c["step"], c["nav"], c["title"], c["lead"])
ui.step_progress(4)

ui.paper_cite(c["paper"], c["paper_url"])
ui.callout(c["data_note"], kind="note")

ui.section("연구 5단계")
ui.step_cards(c["steps"])

ui.section(c["funnel_title"], c["funnel_text"])
funnel = ui.load_csv("gangdong/funnel.csv")
funnel = funnel.copy()
funnel["label"] = funnel.apply(
    lambda r: f"{int(r['count']):,} ({r['share'] * 100:.2f}%)", axis=1
)
funnel["is_addr"] = funnel["stage"].eq("주소 결합")
stage_order = list(funnel["stage"])
# 로그 축에서 막대가 보이도록 시작점을 1로 둔다.
funnel_chart = (
    alt.Chart(funnel)
    .mark_bar(cornerRadiusEnd=4)
    .encode(
        y=alt.Y("stage:N", sort=stage_order, title=None),
        x=alt.X(
            "count:Q",
            scale=alt.Scale(type="log", domainMin=1),
            title="건수 (로그)",
        ),
        x2=alt.datum(1),
        color=alt.condition(
            "datum.is_addr",
            alt.value(ui.PALETTE["orange"]),
            alt.value(ui.PALETTE["blue"]),
        ),
        tooltip=[
            alt.Tooltip("stage:N", title="단계"),
            alt.Tooltip("count:Q", format=",", title="건수"),
            alt.Tooltip("share:Q", format=".2%", title="비율"),
            alt.Tooltip("note:N", title="설명"),
        ],
    )
    .properties(height=300)
)
funnel_text = (
    alt.Chart(funnel)
    .mark_text(align="left", dx=6, fontSize=12, fontWeight="bold")
    .encode(
        y=alt.Y("stage:N", sort=stage_order),
        x="count:Q",
        text="label:N",
        color=alt.value(ui.PALETTE["ink"]),
    )
)
st.altair_chart(funnel_chart + funnel_text, use_container_width=True)

ui.section("키워드 빈도 (논문 Table 2 · Table 4)")
kw = ui.load_csv("gangdong/paper_keywords.csv")
t2 = kw[kw["table"] == "Table 2"].copy()
t4 = kw[kw["table"] == "Table 4"].copy()
# 강조는 Table 4 「명칭」만(Table 2 「공사」는 강조하지 않음).
t2["is_hot"] = False
t4["is_hot"] = t4["keyword"].eq("명칭")

k1, k2 = st.columns(2)
with k1:
    st.caption("Table 2 · 서울 전체")
    ch2 = (
        alt.Chart(t2)
        .mark_bar(cornerRadiusEnd=3)
        .encode(
            y=alt.Y("keyword:N", sort="-x", title=None),
            x=alt.X("count:Q", title="원문 빈도", axis=alt.Axis(tickCount=4, format=",")),
            color=alt.value(ui.PALETTE["sky"]),
            tooltip=[
                alt.Tooltip("keyword:N", title="키워드"),
                alt.Tooltip("keyword_en:N", title="영문"),
                alt.Tooltip("count:Q", format=",", title="빈도"),
                alt.Tooltip("scope:N", title="범위"),
            ],
        )
        .properties(height=320)
    )
    lab2 = (
        alt.Chart(t2)
        .mark_text(align="left", dx=4, fontSize=11)
        .encode(
            y=alt.Y("keyword:N", sort="-x"),
            x="count:Q",
            text=alt.Text("count:Q", format=","),
            color=alt.value(ui.PALETTE["ink"]),
        )
    )
    st.altair_chart(ch2 + lab2, use_container_width=True)
with k2:
    st.caption("Table 4 · 고덕·강일")
    ch4 = (
        alt.Chart(t4)
        .mark_bar(cornerRadiusEnd=3)
        .encode(
            y=alt.Y("keyword:N", sort="-x", title=None),
            x=alt.X("count:Q", title="원문 빈도", axis=alt.Axis(tickCount=4, format=",")),
            color=alt.condition(
                "datum.is_hot",
                alt.value(ui.PALETTE["orange"]),
                alt.value(ui.PALETTE["teal"]),
            ),
            tooltip=[
                alt.Tooltip("keyword:N", title="키워드"),
                alt.Tooltip("keyword_en:N", title="영문"),
                alt.Tooltip("count:Q", format=",", title="빈도"),
                alt.Tooltip("scope:N", title="범위"),
            ],
        )
        .properties(height=320)
    )
    lab4 = (
        alt.Chart(t4)
        .mark_text(align="left", dx=4, fontSize=11)
        .encode(
            y=alt.Y("keyword:N", sort="-x"),
            x="count:Q",
            text=alt.Text("count:Q", format=","),
            color=alt.value(ui.PALETTE["ink"]),
        )
    )
    st.altair_chart(ch4 + lab4, use_container_width=True)

ui.section(c["topic_title"], c["topic_text"])
topics = ui.load_csv("gangdong/paper_topics.csv")
t5 = topics[topics["table"] == "Table 5"].sort_values("topic_no")
t3 = topics[topics["table"] == "Table 3"].sort_values("topic_no")
tcols = st.columns(len(t5))
for col, (_, row) in zip(tcols, t5.iterrows()):
    words = [w.strip() for w in str(row["keywords"]).split(",") if w.strip()]
    with col:
        ui.topic_card(
            f"{int(row['topic_no'])}. {row['label']}",
            words,
            hot=int(row["topic_no"]) == 1,
        )

with st.expander("Table 3 · 서울 전체 다섯 토픽", icon=":material/topic:"):
    for _, row in t3.iterrows():
        words = [w.strip() for w in str(row["keywords"]).split(",") if w.strip()]
        st.markdown(ui.md(f"**{int(row['topic_no'])}. {row['label']}**"))
        ui.chip_row(words)

ui.section(c["map_title"], c["map_text"])
dong = ui.load_geojson("gangdong/dong.geojson")
river = ui.load_geojson("gangdong/mangwolcheon.geojson")
fac = ui.load_csv("gangdong/facilities.csv")

FOCUS_COLORS = {
    "고덕1동": "#0b3c8c",
    "고덕2동": "#2f6fd0",
    "강일동": "#7fa9e6",
}
PREFIX = "서울특별시 강동구 "


def _ring_centroid(coords: list) -> tuple[float, float]:
    lons = [c[0] for c in coords]
    lats = [c[1] for c in coords]
    return sum(lons) / len(lons), sum(lats) / len(lats)


def _feature_centroid(geom: dict) -> tuple[float, float]:
    if geom["type"] == "Polygon":
        return _ring_centroid(geom["coordinates"][0])
    if geom["type"] == "MultiPolygon":
        return _ring_centroid(geom["coordinates"][0][0])
    return 0.0, 0.0


label_rows = []
for feat in dong["features"]:
    nm = feat["properties"].get("adm_nm", "")
    short = nm.replace(PREFIX, "") if nm.startswith(PREFIX) else nm
    feat["properties"]["short_nm"] = short
    if short in FOCUS_COLORS:
        feat["properties"]["fill_key"] = short
        lon, lat = _feature_centroid(feat["geometry"])
        label_rows.append({"name": short, "lon": lon, "lat": lat})
    else:
        feat["properties"]["fill_key"] = "기타"

fill_domain = ["고덕1동", "고덕2동", "강일동", "기타"]
fill_range = [FOCUS_COLORS["고덕1동"], FOCUS_COLORS["고덕2동"], FOCUS_COLORS["강일동"], "#d9e2ef"]

dong_chart = (
    alt.Chart(alt.Data(values=dong["features"]))
    .mark_geoshape(stroke="white", strokeWidth=2)
    .encode(
        color=alt.Color(
            "properties.fill_key:N",
            scale=alt.Scale(domain=fill_domain, range=fill_range),
            legend=None,
        ),
        tooltip=[alt.Tooltip("properties.adm_nm:N", title="행정동")],
    )
    .project(type="mercator")
)

def _halo_text(df: pd.DataFrame, color: str, size: int = 12, **kw) -> alt.LayerChart:
    """흰 테두리 글자: 테두리 층을 먼저, 글자 층을 위에 그린다(한 층에 stroke를 주면 글자를 덮는다)."""
    base = alt.Chart(df).encode(longitude="lon:Q", latitude="lat:Q", text="name:N").project(type="mercator")
    halo = base.mark_text(fontSize=size, fontWeight="bold", stroke="white", strokeWidth=4,
                          strokeJoin="round", color="white", **kw)
    ink = base.mark_text(fontSize=size, fontWeight="bold", color=color, **kw)
    return halo + ink


dong_labels = _halo_text(pd.DataFrame(label_rows), ui.PALETTE["navy"], 12)

river_chart = (
    alt.Chart(alt.Data(values=river["features"]))
    .mark_geoshape(filled=False, stroke=ui.PALETTE["sky"], strokeWidth=4)
    .encode(tooltip=[alt.Tooltip("properties.name:N", title="하천")])
    .project(type="mercator")
)

fac = fac.copy()
cat_domain = sorted(fac["category"].unique())
cat_range = [
    ui.PALETTE["blue"],
    ui.PALETTE["teal"],
    ui.PALETTE["violet"],
    ui.PALETTE["orange"],
    ui.PALETTE["rose"],
    ui.PALETTE["gray"],
][: len(cat_domain)]
shape_domain = cat_domain
shape_range = ["circle", "square", "diamond", "triangle", "cross", "stroke"][
    : len(cat_domain)
]

# 별 모양(SVG 경로, -1~1 좌표). vega-lite에는 star 기본 모양이 없다.
STAR = ("M0,-1L0.2245,-0.309L0.9511,-0.309L0.3633,0.118L0.5878,0.809L0,0.382"
        "L-0.5878,0.809L-0.3633,0.118L-0.9511,-0.309L-0.2245,-0.309Z")

others = fac[fac["layer"] != "riverpark"]
riverpark = fac[fac["layer"] == "riverpark"]

pts = (
    alt.Chart(others)
    .mark_point(filled=True, size=140)
    .encode(
        longitude="lon:Q",
        latitude="lat:Q",
        color=alt.Color(
            "category:N",
            scale=alt.Scale(domain=cat_domain, range=cat_range),
            title="시설",
        ),
        shape=alt.Shape(
            "category:N",
            scale=alt.Scale(domain=shape_domain, range=shape_range),
            legend=None,
        ),
        tooltip=[
            alt.Tooltip("name:N", title="이름"),
            alt.Tooltip("category:N", title="범주"),
            alt.Tooltip("note:N", title="비고"),
        ],
    )
    .project(type="mercator")
)

stars = (
    alt.Chart(riverpark)
    .mark_point(shape=STAR, filled=True, size=520, color=ui.PALETTE["orange"],
                stroke="white", strokeWidth=1.5, opacity=1)
    .encode(
        longitude="lon:Q",
        latitude="lat:Q",
        tooltip=[
            alt.Tooltip("name:N", title="이름"),
            alt.Tooltip("category:N", title="범주"),
            alt.Tooltip("note:N", title="비고"),
        ],
    )
    .project(type="mercator")
)
star_labels = _halo_text(riverpark[["name", "lon", "lat"]], ui.PALETTE["orange"], 13,
                         align="right", dx=-16, dy=-14)

st.altair_chart(
    (dong_chart + river_chart + pts + stars + star_labels + dong_labels).properties(
        height=460
    ),
    use_container_width=True,
)
st.caption(ui.md(c["map_note"]))

ui.section(c["contrast_title"])
ui.compare_table(["", "한국 민원", "뉴욕 311"], c["contrast"])

review = c["review"]
with st.expander(review["title"], expanded=False, icon=":material/rate_review:"):
    st.markdown(ui.md(f"**목적**  \n{review['aim']}"))
    st.markdown("**한계**")
    for item in review["limits"]:
        st.markdown(ui.md(f"- {item}"))
    st.markdown("**의의**")
    for item in review["merits"]:
        st.markdown(ui.md(f"- {item}"))
    ui.callout(review["verdict"], kind="key")
    st.caption(ui.md(review["note"]))

ui.pager("app_pages/final_3.py", "app_pages/final_5.py")
