"""100가지 질문으로 보는 뉴욕인의 삶 — 문항별 통계와 배경 지식.
실행(저장소 루트에서): streamlit run questions/app.py
"""
import streamlit as st

import qlib
import state

st.set_page_config(page_title="100가지 질문 · 뉴욕 311", page_icon=":material/quiz:", layout="wide")

pages = {
    "질문 앱": [
        st.Page("app_pages/index.py", title="목차", icon=":material/list:", default=True),
        st.Page("app_pages/question.py", title="질문 보기", icon=":material/help:", url_path="q"),
        st.Page("app_pages/concepts.py", title="개념 사전", icon=":material/menu_book:", url_path="concepts"),
        st.Page("app_pages/labs.py", title="체험실", icon=":material/science:", url_path="labs"),
        st.Page("app_pages/talks.py", title="발표후보", icon=":material/co_present:", url_path="talks"),
        st.Page("app_pages/heat.py", title="난방 민원·열 센서", icon=":material/thermostat:", url_path="heat"),
    ],
    "최종 발표": [
        st.Page("app_pages/final_1.py", title="① 논문으로 본 311", icon=":material/menu_book:", url_path="final-1"),
        st.Page("app_pages/final_2.py", title="② 외국 데이터 재현", icon=":material/replay:", url_path="final-2"),
        st.Page("app_pages/final_3.py", title="③ 한국 데이터의 장벽", icon=":material/block:", url_path="final-3"),
        st.Page("app_pages/final_4.py", title="④ 강동구: 글과 위치", icon=":material/map:", url_path="final-4"),
        st.Page("app_pages/final_5.py", title="⑤ 제안과 맺음", icon=":material/flag:", url_path="final-5"),
    ],
}
pg = st.navigation(pages)
pg.run()
# 최종 발표 쪽에서는 100문항 「나의 진도」 사이드바를 숨긴다.
if not (pg.url_path or "").startswith("final-"):
    state.render_sidebar(len(qlib.questions()), qlib.concepts())
