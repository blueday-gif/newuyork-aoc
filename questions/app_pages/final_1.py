"""최종 발표 1쪽 — 논문으로 본 311."""
import streamlit as st

from components import final_ui as ui

ui.inject_css()
ui.alt_theme()
c = ui.content()["p1"]
ui.hero(c["step"], c["nav"], c["title"], c["lead"])
ui.step_progress(1)

hooks = c["hooks"]
cols = st.columns(len(hooks))
for col, h in zip(cols, hooks):
    with col:
        ui.stat_card(
            h["label"],
            h["value"],
            h["text"],
            tone="blue",
            source=h.get("source", ""),
            url=h.get("url", ""),
        )

ui.section(
    "311만 볼 때의 문제 → 연구자의 해법",
    "각 카드는 같은 한계를 다른 방법으로 넘어 본 연구다.",
)

papers = c["papers"]
majors = [p for p in papers if not p.get("minor")]
minors = [p for p in papers if p.get("minor")]

row1 = st.columns(3)
for col, p in zip(row1, majors[:3]):
    with col:
        ui.paper_card(p)

row2 = st.columns(2)
for col, p in zip(row2, majors[3:5]):
    with col:
        ui.paper_card(p)

if minors:
    st.caption("보조 카드")
    narrow = st.columns([1, 2, 1])
    with narrow[1]:
        ui.paper_card(minors[0])

ui.callout(c["bridge"], kind="key")

quiz = c["quiz"]
with st.expander(quiz["title"], icon=":material/quiz:"):
    for item in quiz["items"]:
        st.markdown(ui.md(f"- {item}"))

ui.pager(None, "app_pages/final_2.py")
