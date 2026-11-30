"""최종 발표 2쪽 — 외국 데이터 재현."""
import altair as alt
import pandas as pd
import streamlit as st

from components import final_ui as ui

# 감사관 Turn Up the Heat 2025 Update 본문 수치(toml p1 감사관 카드·원문 URL).
COMPTROLLER = (1283, 901)
# Ramphal et al. 2022 Environmental Research 206, 112254 (toml p1 Ramphal 카드).
PAPER_GROWTH = (103, 50)

# ③ RTM 두 집단 색(막대·기울기 공통). 회청색 / 청록.
RTM_GROUPS = ["센서 없는 상위 1,000곳", "센서(HSP) 건물"]
RTM_COLORS = ["#5b7c99", ui.PALETTE["teal"]]

ui.inject_css()
ui.alt_theme()
c = ui.content()["p2"]
ui.hero(c["step"], c["nav"], c["title"], c["lead"])
ui.step_progress(2)

heat, noise = c["heat"], c["noise"]
tab_heat, tab_noise = st.tabs([heat["tab"], noise["tab"]])


def _pct_range(series: pd.Series) -> str:
    lo, hi = float(series.min()) * 100, float(series.max()) * 100
    return f"{lo:.1f}~{hi:.1f}%"


def _times_range(series: pd.Series) -> str:
    lo, hi = float(series.min()), float(series.max())
    return f"{lo:.1f}~{hi:.1f}배"


with tab_heat:
    st.caption(ui.md(heat["data"]))
    chronic = ui.load_csv("heat_chronic.csv")
    seasons = ui.load_csv("heat_seasons.csv")
    rtm = ui.load_csv("heat_rtm.csv")

    n_base = int(float(chronic.loc[0, "value"]))
    n_persist = int(float(chronic.loc[1, "value"]))
    share = float(chronic.loc[2, "value"])
    comptroller_note = str(chronic.loc[3, "value"])

    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.metric(
            "7시즌 내내 만성",
            f"{n_persist:,}곳",
            delta=f"{n_base:,}곳 중 {share * 100:.1f}%",
            delta_color="off",
            delta_arrow="off",
            border=True,
        )
    with m2:
        st.metric(
            "감사관(2017~24)",
            f"{COMPTROLLER[1]:,}곳",
            delta=f"{COMPTROLLER[0]:,}곳 중 70%",
            delta_color="off",
            delta_arrow="off",
            border=True,
            help=comptroller_note,
        )
    with m3:
        st.metric(
            "목록이 짚은 신고일",
            _pct_range(seasons["list_share_days"]),
            border=True,
        )
    with m4:
        st.metric(
            "무작위 대비",
            _times_range(seasons["times_random"]),
            border=True,
        )

    ui.section(heat["chronic_title"], heat["chronic_text"])
    chronic_df = pd.DataFrame(
        [
            {"출처": "우리 재현", "단계": "다섯 시즌 내내", "곳": n_base},
            {"출처": "우리 재현", "단계": "그중 7시즌까지 남음", "곳": n_persist},
            {"출처": "감사관", "단계": "다섯 시즌 내내", "곳": COMPTROLLER[0]},
            {"출처": "감사관", "단계": "그중 7시즌까지 남음", "곳": COMPTROLLER[1]},
        ]
    )
    stage_order = ["다섯 시즌 내내", "그중 7시즌까지 남음"]
    source_order = ["우리 재현", "감사관"]
    chronic_chart = (
        alt.Chart(chronic_df)
        .mark_bar(cornerRadiusEnd=3)
        .encode(
            x=alt.X(
                "단계:N",
                title=None,
                sort=stage_order,
                axis=alt.Axis(labelAngle=0, labelLimit=160),
            ),
            xOffset=alt.XOffset("출처:N", sort=source_order),
            y=alt.Y("곳:Q", title="곳"),
            color=alt.Color(
                "출처:N",
                scale=alt.Scale(domain=source_order, range=[ui.PALETTE["blue"], ui.PALETTE["orange"]]),
                title="출처",
            ),
            tooltip=[
                alt.Tooltip("출처:N", title="출처"),
                alt.Tooltip("단계:N", title="단계"),
                alt.Tooltip("곳:Q", title="곳", format=","),
            ],
        )
        .properties(height=300)
    )
    labels = (
        alt.Chart(chronic_df)
        .mark_text(dy=-8, fontSize=12, fontWeight="bold")
        .encode(
            x=alt.X("단계:N", sort=stage_order),
            xOffset=alt.XOffset("출처:N", sort=source_order),
            y="곳:Q",
            text="곳:Q",
            color=alt.value(ui.PALETTE["ink"]),
        )
    )
    st.altair_chart(chronic_chart + labels, use_container_width=True)

    ui.section(heat["list_title"], heat["list_text"])
    mode = st.segmented_control(
        "지표",
        ["신고일", "위반"],
        default="신고일",
        key="heat_list_mode",
    ) or "신고일"
    if mode == "신고일":
        cols = {
            "목록": "list_share_days",
            "세대 수 많은 순": "units_share_days",
            "무작위": "random_share_days",
        }
    else:
        cols = {
            "목록": "list_share_violations",
            "세대 수 많은 순": "units_share_violations",
            "무작위": "random_share_violations",
        }
    group_order = ["목록", "세대 수 많은 순", "무작위"]
    list_rows = []
    for _, r in seasons.iterrows():
        for label, col in cols.items():
            list_rows.append(
                {
                    "시즌": r["season"],
                    "구분": label,
                    "몫": float(r[col]) * 100,
                }
            )
    list_df = pd.DataFrame(list_rows)
    list_chart = (
        alt.Chart(list_df)
        .mark_bar(cornerRadiusEnd=2)
        .encode(
            x=alt.X(
                "시즌:N",
                title=None,
                axis=alt.Axis(labelAngle=0, labelLimit=160),
            ),
            xOffset=alt.XOffset("구분:N", sort=group_order),
            y=alt.Y("몫:Q", title=f"{mode} 몫 (%)"),
            color=alt.Color(
                "구분:N",
                scale=alt.Scale(
                    domain=group_order,
                    range=[ui.PALETTE["blue"], ui.PALETTE["teal"], ui.PALETTE["gray"]],
                ),
                title="구분",
            ),
            tooltip=[
                alt.Tooltip("시즌:N", title="시즌"),
                alt.Tooltip("구분:N", title="구분"),
                alt.Tooltip("몫:Q", format=".1f", title="%"),
            ],
        )
        .properties(height=320)
    )
    list_labels = (
        alt.Chart(list_df)
        .mark_text(dy=-6, fontSize=10)
        .encode(
            x=alt.X("시즌:N"),
            xOffset=alt.XOffset("구분:N", sort=group_order),
            y="몫:Q",
            text=alt.Text("몫:Q", format=".1f"),
            color=alt.value(ui.PALETTE["ink"]),
        )
    )
    st.altair_chart(list_chart + list_labels, use_container_width=True)
    ui.callout(heat["list_note"], kind="note")

    ui.section(heat["rtm_title"], heat["rtm_text"])
    rtm = rtm.copy()
    rtm["change_pct"] = rtm["change"] * 100
    rtm["label_pct"] = rtm["change_pct"].map(lambda v: f"{v:+.0f}%")
    # 양수는 막대 위, 음수는 막대 아래에 % 라벨.
    rtm["label_y"] = rtm["change_pct"].map(lambda v: v + (2.5 if v >= 0 else -2.5))
    rtm["is_pandemic"] = rtm["year"].astype(int).eq(2020)
    rtm["note"] = rtm["is_pandemic"].map(
        lambda x: "팬데믹 첫 겨울" if x else "다음 해 변화"
    )
    rtm_bar = (
        alt.Chart(rtm)
        .mark_bar(cornerRadiusEnd=2)
        .encode(
            x=alt.X("year:O", title="연도", axis=alt.Axis(labelAngle=0)),
            xOffset=alt.XOffset("group:N", sort=RTM_GROUPS),
            y=alt.Y("change_pct:Q", title="신고일 변화 (%)"),
            color=alt.Color(
                "group:N",
                scale=alt.Scale(domain=RTM_GROUPS, range=RTM_COLORS),
                title="집단",
            ),
            opacity=alt.condition(
                "datum.is_pandemic",
                alt.value(0.35),
                alt.value(0.95),
            ),
            tooltip=[
                alt.Tooltip("group:N", title="집단"),
                alt.Tooltip("year:O", title="연도"),
                alt.Tooltip("change_pct:Q", format=".1f", title="변화(%)"),
                alt.Tooltip("note:N", title="비고"),
            ],
        )
        .properties(height=300)
    )
    rtm_labels = (
        alt.Chart(rtm)
        .mark_text(fontSize=11, fontWeight="bold")
        .encode(
            x=alt.X("year:O"),
            xOffset=alt.XOffset("group:N", sort=RTM_GROUPS),
            y="label_y:Q",
            text="label_pct:N",
            color=alt.value(ui.PALETTE["ink"]),
        )
    )
    zero = (
        alt.Chart(pd.DataFrame({"y": [0]}))
        .mark_rule(strokeDash=[4, 4], color=ui.PALETTE["ink"])
        .encode(y="y:Q")
    )
    st.altair_chart(rtm_bar + rtm_labels + zero, use_container_width=True)

    slope_rows = []
    for _, r in rtm.iterrows():
        for stage, days in (("직전 1년", r["before_days"]), ("다음 1년", r["after_days"])):
            slope_rows.append(
                {
                    "집단": r["group"],
                    "year": int(r["year"]),
                    "단계": stage,
                    "신고일": float(days),
                    "is_pandemic": bool(r["is_pandemic"]),
                }
            )
    slope = pd.DataFrame(slope_rows)
    stage_slope = ["직전 1년", "다음 1년"]
    slope_chart = (
        alt.Chart(slope)
        .mark_line(point=True)
        .encode(
            x=alt.X(
                "단계:N",
                sort=stage_slope,
                title=None,
                axis=alt.Axis(labelAngle=0, labelLimit=160),
            ),
            y=alt.Y("신고일:Q", title="필지당 신고일"),
            color=alt.Color(
                "집단:N",
                scale=alt.Scale(domain=RTM_GROUPS, range=RTM_COLORS),
                title="집단",
            ),
            detail="year:N",
            opacity=alt.condition(
                "datum.is_pandemic",
                alt.value(0.3),
                alt.value(0.85),
            ),
            tooltip=[
                alt.Tooltip("집단:N", title="집단"),
                alt.Tooltip("year:N", title="연도"),
                alt.Tooltip("단계:N", title="시기"),
                alt.Tooltip("신고일:Q", format=".1f", title="신고일"),
            ],
        )
        .properties(height=280)
    )
    st.altair_chart(slope_chart, use_container_width=True)

    ui.callout(heat["rtm_caveat"], kind="note")
    ui.callout(heat["punchline"], kind="twist", large=True)


with tab_noise:
    st.caption(ui.md(noise["data"]))
    growth = ui.load_csv("ramphal_growth.csv")
    july = ui.load_csv("ramphal_july_by_year.csv")
    gap = ui.load_csv("ramphal_gap_by_year.csv")

    ui.section(noise["growth_title"], noise["growth_text"])
    q1 = float(growth.loc[growth["quartile"].str.startswith("Q1"), "growth_pct"].iloc[0])
    q4 = float(growth.loc[growth["quartile"].str.startswith("Q4"), "growth_pct"].iloc[0])
    growth_df = pd.DataFrame(
        [
            {"분위": "Q1(저소득)", "출처": "우리 재현", "증가율": q1},
            {"분위": "Q4(고소득)", "출처": "우리 재현", "증가율": q4},
            {"분위": "Q1(저소득)", "출처": "논문", "증가율": PAPER_GROWTH[0]},
            {"분위": "Q4(고소득)", "출처": "논문", "증가율": PAPER_GROWTH[1]},
        ]
    )
    growth_chart = (
        alt.Chart(growth_df)
        .mark_bar(cornerRadiusEnd=3)
        .encode(
            x=alt.X("분위:N", title=None, axis=alt.Axis(labelAngle=0)),
            xOffset=alt.XOffset("출처:N", sort=["우리 재현", "논문"]),
            y=alt.Y("증가율:Q", title="2019→2020 증가율 (%)"),
            color=alt.Color(
                "출처:N",
                scale=alt.Scale(
                    domain=["우리 재현", "논문"],
                    range=[ui.PALETTE["blue"], ui.PALETTE["violet"]],
                ),
                title="출처",
            ),
            tooltip=[
                alt.Tooltip("분위:N", title="분위"),
                alt.Tooltip("출처:N", title="출처"),
                alt.Tooltip("증가율:Q", format=".1f", title="증가율(%)"),
            ],
        )
        .properties(height=300)
    )
    growth_labels = (
        alt.Chart(growth_df)
        .mark_text(dy=-8, fontSize=12, fontWeight="bold")
        .encode(
            x="분위:N",
            xOffset=alt.XOffset("출처:N", sort=["우리 재현", "논문"]),
            y="증가율:Q",
            text=alt.Text("증가율:Q", format=".0f"),
            color=alt.value(ui.PALETTE["ink"]),
        )
    )
    st.altair_chart(growth_chart + growth_labels, use_container_width=True)

    ui.section(noise["gap_title"], noise["gap_text"])
    q_order = ["Q1(저소득)", "Q2", "Q3", "Q4(고소득)"]
    july_chart = (
        alt.Chart(july)
        .mark_line(point=True)
        .encode(
            x=alt.X("year:O", title="연도", axis=alt.Axis(labelAngle=0)),
            y=alt.Y("per100k:Q", title="7월 10만 명당"),
            color=alt.Color(
                "quartile:N",
                scale=alt.Scale(domain=q_order, range=ui.QUARTILE_COLORS),
                title="분위",
            ),
            tooltip=[
                alt.Tooltip("year:O", title="연도"),
                alt.Tooltip("quartile:N", title="분위"),
                alt.Tooltip("per100k:Q", format=".1f", title="10만 명당"),
            ],
        )
        .properties(height=320)
    )
    rules = pd.DataFrame(
        [
            {"year": 2020, "label": "팬데믹"},
            {"year": 2014, "label": "311 체계 변경"},
        ]
    )
    rule_2020 = (
        alt.Chart(rules[rules["year"] == 2020])
        .mark_rule(color=ui.PALETTE["rose"], strokeWidth=2)
        .encode(x="year:O")
    )
    rule_2014 = (
        alt.Chart(rules[rules["year"] == 2014])
        .mark_rule(color=ui.PALETTE["gray"], strokeDash=[6, 4], strokeWidth=1.5)
        .encode(x="year:O")
    )
    # 규칙선 오른쪽 위 + 흰 스트로크(할로)로 선과 겹치지 않게.
    rule_labels = (
        alt.Chart(rules)
        .mark_text(
            align="left",
            baseline="bottom",
            dx=12,
            dy=-8,
            fontSize=12,
            fontWeight="bold",
            stroke="white",
            strokeWidth=4,
        )
        .encode(
            x="year:O",
            y=alt.value(22),
            text="label:N",
            color=alt.value(ui.PALETTE["ink"]),
        )
    )
    st.altair_chart(
        july_chart + rule_2020 + rule_2014 + rule_labels,
        use_container_width=True,
    )

    gap = gap.copy()
    gap["label_on"] = gap["year"].isin([2010, 2019, 2020, 2026])
    gap_line = (
        alt.Chart(gap)
        .mark_line(point=True, color=ui.PALETTE["blue"])
        .encode(
            x=alt.X("year:O", title="연도", axis=alt.Axis(labelAngle=0)),
            y=alt.Y("gap:Q", title="저소득 ÷ 고소득 (배)"),
            tooltip=[
                alt.Tooltip("year:O", title="연도"),
                alt.Tooltip("gap:Q", format=".2f", title="격차"),
            ],
        )
        .properties(height=300)
    )
    gap_text = (
        alt.Chart(gap[gap["label_on"]])
        .mark_text(dy=-10, fontSize=12, fontWeight="bold", color=ui.PALETTE["navy"])
        .encode(
            x="year:O",
            y="gap:Q",
            text=alt.Text("gap:Q", format=".2f"),
        )
    )
    one = (
        alt.Chart(pd.DataFrame({"y": [1]}))
        .mark_rule(strokeDash=[4, 4], color=ui.PALETTE["gray"])
        .encode(y="y:Q")
    )
    st.altair_chart(gap_line + gap_text + one, use_container_width=True)

    ui.callout(noise["caveat"], kind="note")
    st.markdown(ui.md(noise["more"]))
    st.page_link(
        "app_pages/talks.py",
        label="발표후보에서 자세히 보기",
        icon=":material/co_present:",
    )

ui.pager("app_pages/final_1.py", "app_pages/final_3.py")
