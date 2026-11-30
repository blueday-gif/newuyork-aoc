"""최종 발표 5쪽 — 제안과 맺음."""
import streamlit as st

from components import final_ui as ui

ui.inject_css()
ui.alt_theme()
c = ui.content()["p5"]
ui.hero(c["step"], c["nav"], c["title"], c["lead"])
ui.step_progress(5)

ui.section("제안 세 가지")
tones = ["teal", "blue", "violet"]
pcols = st.columns(len(c["proposals"]))
for i, (col, p, tone) in enumerate(zip(pcols, c["proposals"], tones), start=1):
    with col:
        ui.proposal_card(
            p["icon"],
            p["title"],
            p["text"],
            p["link"],
            tone=tone,
            n=i,
        )

ui.section("맺음")
for i, line in enumerate(c["close"]["lines"], start=1):
    ui.close_line(i, line, show_concl=(i == 1))

ui.quote_box(c["close"]["reflection"])

ui.section("출처")
for group in c["sources"]:
    st.markdown(ui.md(f"**{group['group']}**"))
    for title, url in group["items"]:
        st.markdown(ui.md(f"- [{title}]({url})"))

ui.pager("app_pages/final_4.py", "app_pages/final_1.py")
