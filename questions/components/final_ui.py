"""최종 발표 5쪽 공통 디자인·차트 도우미."""
from __future__ import annotations

import html
import json
import re
import tomllib
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

FDIR: Path = Path(__file__).resolve().parents[1] / "data" / "final"
_CONTENT_PATH: Path = Path(__file__).resolve().parents[1] / "content" / "final_talk.toml"
# CONTENT는 content()로 읽는다(캐시·mtime 키). 모듈 상수로 미리 두지 않는다.

PALETTE = {
    "navy": "#13294b",
    "blue": "#2457a7",
    "sky": "#4f8fd8",
    "teal": "#1f9e89",
    "orange": "#e07b39",
    "rose": "#c94f6d",
    "violet": "#8e5cc4",
    "gray": "#6b7a8f",
    "ink": "#263445",
}
QUARTILE_COLORS = ["#0b3c8c", "#2f6fd0", "#7fa9e6", "#c5d7f2"]

_PAGES = {
    1: "app_pages/final_1.py",
    2: "app_pages/final_2.py",
    3: "app_pages/final_3.py",
    4: "app_pages/final_4.py",
    5: "app_pages/final_5.py",
}
_CIRCLES = "①②③④⑤"
_TONE_BORDER = {
    "blue": PALETTE["blue"],
    "navy": PALETTE["navy"],
    "teal": PALETTE["teal"],
    "orange": PALETTE["orange"],
    "rose": PALETTE["rose"],
    "violet": PALETTE["violet"],
    "gray": PALETTE["gray"],
    "sky": PALETTE["sky"],
}


def _mtime(path: Path) -> int:
    return path.stat().st_mtime_ns if path.exists() else 0


def md(text: str) -> str:
    """마크다운으로 넣는 toml 문장. ~가 두 번이면 취소선이 되므로 \\~로 바꾼다."""
    return (text or "").replace("~", r"\~")


def md_strong(text: str) -> str:
    """html.escape 뒤 **…** → <strong>, `…` → <code>."""
    out = html.escape(text or "")
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"`(.+?)`", r"<code>\1</code>", out)
    return out


@st.cache_data(ttl="1h", max_entries=2)
def _content(mtime: int) -> dict:
    return tomllib.loads(_CONTENT_PATH.read_text(encoding="utf-8"))


def content() -> dict:
    return _content(_mtime(_CONTENT_PATH))


@st.cache_data(ttl="1h", max_entries=40)
def _load_csv(name: str, mtime: int) -> pd.DataFrame:
    return pd.read_csv(FDIR / name, encoding="utf-8-sig")


def load_csv(name: str) -> pd.DataFrame:
    return _load_csv(name, _mtime(FDIR / name)).copy()


@st.cache_data(ttl="1h", max_entries=10)
def _load_geojson(name: str, mtime: int) -> dict:
    return json.loads((FDIR / name).read_text(encoding="utf-8"))


def load_geojson(name: str) -> dict:
    return _load_geojson(name, _mtime(FDIR / name))


def inject_css() -> None:
    st.html(
        f"""<style>
.final-hero {{
  background: linear-gradient(120deg, {PALETTE["navy"]}, {PALETTE["blue"]} 55%, {PALETTE["teal"]});
  color: #fff; border-radius: 18px; padding: 1.6rem 1.8rem 1.5rem;
  margin: 0 0 1rem 0; position: relative; overflow: hidden;
  box-shadow: 0 12px 32px rgba(19,41,75,.28);
}}
.final-hero .step {{
  font-size: 64px; font-weight: 800; opacity: .22; line-height: 1;
  letter-spacing: -.04em; margin-right: .55rem;
}}
.final-hero .nav {{
  display: inline-block; font-size: 12px; letter-spacing: .14em;
  text-transform: uppercase; opacity: .85; font-weight: 600;
  vertical-align: super; margin-top: .35rem;
}}
.final-hero h1 {{
  font-size: clamp(1.45rem, 2.4vw, 2.05rem); font-weight: 800;
  margin: .55rem 0 .45rem; line-height: 1.25; word-break: keep-all;
}}
.final-hero .lead {{
  font-size: 17px; line-height: 1.55; opacity: .95; max-width: 52rem;
  word-break: keep-all; margin: 0;
}}
.final-progress {{
  display: grid; grid-template-columns: repeat(5, 1fr); gap: .4rem;
  margin: 0 0 1.25rem 0;
}}
.final-progress .cell {{
  border-radius: 10px; padding: .55rem .4rem; text-align: center;
  font-size: 13px; font-weight: 600; word-break: keep-all;
  border: 1px solid transparent; text-decoration: none;
  display: block; box-sizing: border-box;
  transition: filter .15s ease, transform .15s ease;
}}
.final-progress a.cell:hover {{
  filter: brightness(1.12); transform: translateY(-1px);
}}
.final-progress .done {{ background: {PALETTE["sky"]}; color: #fff; }}
.final-progress .now {{
  background: {PALETTE["navy"]}; color: #fff; font-weight: 800;
  box-shadow: 0 4px 14px rgba(19,41,75,.35); cursor: default;
}}
.final-progress .todo {{ background: #e8eef6; color: {PALETTE["gray"]}; }}
.final-card {{
  background: #fff; border-radius: 14px; padding: 1rem 1.05rem 1.05rem;
  box-shadow: 0 4px 16px rgba(38,52,69,.08);
  border-top: 4px solid {PALETTE["blue"]};
  transition: transform .15s ease, box-shadow .15s ease;
  height: 100%; word-break: keep-all;
}}
.final-card:hover {{
  transform: translateY(-2px);
  box-shadow: 0 10px 24px rgba(38,52,69,.14);
}}
.final-card .label {{
  font-size: 13px; color: {PALETTE["gray"]}; font-weight: 600;
  letter-spacing: .02em; margin-bottom: .2rem;
}}
.final-card .value {{
  font-size: clamp(1.7rem, 3vw, 2.35rem); font-weight: 800;
  line-height: 1.1; margin: .15rem 0 .35rem;
}}
.final-card .text {{
  font-size: 14px; color: {PALETTE["ink"]}; line-height: 1.45; margin: 0;
}}
.final-card .source {{
  font-size: 12px; color: {PALETTE["gray"]}; margin-top: .55rem;
}}
.final-card .source a {{ color: {PALETTE["blue"]}; text-decoration: none; }}
.final-paper {{
  background: #fff; border-radius: 14px; padding: 1.05rem 1.1rem 1.1rem;
  box-shadow: 0 4px 16px rgba(38,52,69,.08);
  border: 1px solid #e6ebf2; border-left: 4px solid {PALETTE["blue"]};
  height: 100%; word-break: keep-all; transition: transform .15s ease;
}}
.final-paper:hover {{ transform: translateY(-2px); }}
.final-paper.accent {{
  border-color: {PALETTE["orange"]};
  border-left-width: 5px;
  box-shadow: 0 6px 20px rgba(224,123,57,.18);
}}
.final-paper .tag {{
  display: inline-block; font-size: 11px; font-weight: 700;
  color: {PALETTE["rose"]}; background: #fdecee;
  border-radius: 999px; padding: .18rem .55rem; margin-bottom: .45rem;
}}
.final-paper h3 {{
  font-size: 22px; font-weight: 800; margin: 0 0 .25rem;
  color: {PALETTE["navy"]}; line-height: 1.25;
}}
.final-paper .meta {{
  font-size: 13px; color: {PALETTE["gray"]}; margin-bottom: .55rem;
}}
.final-paper .number {{
  font-size: 2rem; font-weight: 800; color: {PALETTE["blue"]};
  line-height: 1.1; margin: .2rem 0 0;
}}
.final-paper .number-label {{
  font-size: 12px; color: {PALETTE["gray"]}; margin-bottom: .65rem;
}}
.final-paper .row {{
  display: grid; grid-template-columns: 1.1rem 1fr; gap: .35rem .45rem;
  font-size: 13.5px; line-height: 1.45; color: {PALETTE["ink"]};
  margin: .28rem 0;
}}
.final-paper .row .ico {{ font-size: 14px; line-height: 1.45; }}
.final-paper a.more {{
  display: inline-block; margin-top: .55rem; font-size: 13px;
  color: {PALETTE["blue"]}; font-weight: 600; text-decoration: none;
}}
.final-paper-cite {{
  background: #fff; border-radius: 14px; padding: 1rem 1.15rem 1.1rem;
  box-shadow: 0 4px 16px rgba(38,52,69,.08);
  border: 1px solid #e6ebf2; border-left: 5px solid {PALETTE["navy"]};
  margin: 0 0 1rem; word-break: keep-all;
}}
.final-paper-cite .badge {{
  display: inline-block; font-size: 11px; font-weight: 800;
  letter-spacing: .06em; padding: .14rem .5rem; border-radius: 6px;
  background: {PALETTE["navy"]}; color: #fff; margin-bottom: .55rem;
}}
.final-paper-cite a {{
  display: block; color: {PALETTE["navy"]}; text-decoration: none;
  font-size: 15.5px; line-height: 1.5; font-weight: 700;
}}
.final-paper-cite a:hover {{ color: {PALETTE["blue"]}; }}
.final-callout {{
  border-radius: 12px; padding: .95rem 1.1rem; margin: .85rem 0 1rem;
  word-break: keep-all; line-height: 1.55; font-size: 15.5px;
  border-left: 5px solid {PALETTE["orange"]};
  background: #fff4ec; color: {PALETTE["ink"]};
}}
.final-callout.note {{
  border-left-color: {PALETTE["gray"]}; background: #f3f5f8;
}}
.final-callout.key {{
  border-left-color: {PALETTE["blue"]}; background: #eef4fc;
  font-size: 17px; font-weight: 600;
}}
.final-callout.punch {{
  font-size: 20px; font-weight: 700; line-height: 1.55;
  padding: 1.35rem 1.45rem; margin: 1.35rem 0 1.6rem;
  box-shadow: 0 8px 24px rgba(224,123,57,.18);
  border-left-width: 6px;
}}
.final-callout .badge {{
  display: inline-block; font-size: 11px; font-weight: 800;
  letter-spacing: .06em; padding: .12rem .45rem; border-radius: 6px;
  margin-right: .4rem; vertical-align: middle;
}}
.final-callout.twist .badge {{ background: {PALETTE["orange"]}; color: #fff; }}
.final-callout.note .badge {{ background: {PALETTE["gray"]}; color: #fff; }}
.final-callout.key .badge {{ background: {PALETTE["blue"]}; color: #fff; }}
.final-callout.punch .badge {{
  font-size: 12px; padding: .18rem .55rem; margin-bottom: .35rem;
}}
.final-section {{
  margin: 1.35rem 0 .55rem; word-break: keep-all;
}}
.final-section h2 {{
  font-size: 1.25rem; font-weight: 800; color: {PALETTE["navy"]};
  margin: 0 0 .3rem; line-height: 1.3;
}}
.final-section p {{
  margin: 0; color: {PALETTE["ink"]}; font-size: 15px; line-height: 1.5;
}}
.final-table {{
  width: 100%; border-collapse: collapse; font-size: 14px;
  word-break: keep-all; margin: .4rem 0 1rem;
  box-shadow: 0 2px 10px rgba(38,52,69,.06); border-radius: 12px;
  overflow: hidden;
}}
.final-table th {{
  background: {PALETTE["navy"]}; color: #fff; text-align: left;
  padding: .65rem .75rem; font-weight: 700;
}}
.final-table td {{
  padding: .6rem .75rem; border-bottom: 1px solid #e8eef6;
  color: {PALETTE["ink"]}; vertical-align: top;
}}
.final-table tr:nth-child(even) td {{ background: #f7f9fc; }}
.final-table tr:hover td {{ background: #eef4fc; }}
.final-chip-row {{ display: flex; flex-wrap: wrap; gap: .35rem; margin: .35rem 0; }}
.final-chip {{
  display: inline-block; background: #eef2f7; color: {PALETTE["ink"]};
  border-radius: 999px; padding: .22rem .65rem; font-size: 13px;
  font-weight: 600;
}}
.final-chip.hot {{
  background: {PALETTE["orange"]}; color: #fff;
}}
.final-step-card {{
  background: #fff; border-radius: 14px; padding: .9rem .85rem;
  box-shadow: 0 3px 12px rgba(38,52,69,.08); height: 100%;
  word-break: keep-all; border: 1px solid #e8eef6;
}}
.final-step-card .num {{
  width: 1.7rem; height: 1.7rem; border-radius: 50%;
  background: {PALETTE["blue"]}; color: #fff; display: inline-flex;
  align-items: center; justify-content: center; font-weight: 800;
  font-size: 13px; margin-bottom: .4rem;
}}
.final-step-card .name {{
  font-weight: 800; color: {PALETTE["navy"]}; margin-bottom: .25rem;
}}
.final-step-card .desc {{
  font-size: 13px; color: {PALETTE["ink"]}; line-height: 1.4;
}}
.final-quote {{
  border-left: 4px solid {PALETTE["violet"]}; background: #f6f1fb;
  border-radius: 0 12px 12px 0; padding: 1rem 1.15rem;
  font-size: 16px; line-height: 1.55; color: {PALETTE["ink"]};
  font-style: italic; word-break: keep-all; margin: 1rem 0;
}}
.final-close-line {{
  display: grid; grid-template-columns: 3rem 1fr; gap: .75rem;
  align-items: start; margin: .85rem 0; word-break: keep-all;
}}
.final-close-line .n {{
  width: 2.6rem; height: 2.6rem; border-radius: 50%;
  background: {PALETTE["navy"]}; color: #fff; font-weight: 800;
  display: flex; align-items: center; justify-content: center;
  font-size: 1.15rem;
}}
.final-close-line .body {{
  font-size: 17px; line-height: 1.55; color: {PALETTE["ink"]};
}}
.final-close-line .concl {{
  display: inline-block; font-size: 11px; font-weight: 800;
  letter-spacing: .08em; background: {PALETTE["teal"]}; color: #fff;
  border-radius: 6px; padding: .12rem .45rem; margin-bottom: .35rem;
}}
.final-pager {{
  display: flex; justify-content: space-between; gap: 1rem;
  margin: 1.75rem 0 .5rem; padding-top: 1rem;
  border-top: 1px solid #e2e8f0;
}}
.final-topic {{
  background: #fff; border-radius: 14px; padding: .9rem 1rem;
  border: 1px solid #e6ebf2; box-shadow: 0 3px 12px rgba(38,52,69,.06);
  height: 100%; word-break: keep-all;
}}
.final-topic.hot {{
  border-color: {PALETTE["orange"]};
  box-shadow: 0 6px 18px rgba(224,123,57,.16);
}}
.final-topic .tlabel {{
  font-weight: 800; color: {PALETTE["navy"]}; margin-bottom: .35rem;
}}
.final-proposal {{
  background: #fff; border-radius: 14px; padding: 1.15rem 1.15rem 1.2rem;
  box-shadow: 0 4px 16px rgba(38,52,69,.08);
  border-top: 4px solid {PALETTE["blue"]};
  height: 100%; word-break: keep-all;
  transition: transform .15s ease, box-shadow .15s ease;
}}
.final-proposal:hover {{
  transform: translateY(-2px);
  box-shadow: 0 10px 24px rgba(38,52,69,.14);
}}
.final-proposal .head {{
  display: flex; align-items: center; gap: .65rem; margin-bottom: .7rem;
}}
.final-proposal .num {{
  flex: 0 0 2.4rem; width: 2.4rem; height: 2.4rem; border-radius: 50%;
  background: {PALETTE["navy"]}; color: #fff; font-weight: 800;
  display: inline-flex; align-items: center; justify-content: center;
  font-size: 1.05rem;
}}
.final-proposal .title {{
  font-size: 20px; font-weight: 800; color: {PALETTE["navy"]};
  line-height: 1.3;
}}
.final-proposal .body {{
  font-size: 14.5px; color: {PALETTE["ink"]}; line-height: 1.5; margin: 0;
}}
.final-proposal .basis {{
  margin-top: .85rem; font-size: 12.5px; color: {PALETTE["gray"]};
  font-weight: 600;
}}
.final-card code, .final-callout code, .final-paper code, .final-section code {{
  background: #eef2f7; padding: .05rem .35rem; border-radius: 4px;
  font-size: .92em;
}}
</style>"""
    )


def alt_theme() -> None:
    """altair 5.5+의 alt.theme API로 등록·사용한다(옛 alt.themes는 경고가 난다)."""
    if alt.theme.active == "final_talk":
        return

    @alt.theme.register("final_talk", enable=True)
    def _theme():
        return alt.theme.ThemeConfig({
            "config": {
                "background": "transparent",
                "view": {"stroke": "transparent"},
                "axis": {
                    "labelFontSize": 12,
                    "titleFontSize": 13,
                    "labelColor": PALETTE["ink"],
                    "titleColor": PALETTE["gray"],
                    "gridColor": "#e8eef6",
                    "domainColor": "#cfd8e6",
                    "tickColor": "#cfd8e6",
                },
                "axisX": {
                    "labelAngle": 0,
                    "labelLimit": 160,
                    "labelOverlap": False,
                },
                "legend": {
                    "labelFontSize": 12,
                    "titleFontSize": 12,
                    "labelColor": PALETTE["ink"],
                    "titleColor": PALETTE["gray"],
                },
                "title": {"fontSize": 14, "color": PALETTE["navy"]},
            }
        })


def hero(step: str, nav: str, title: str, lead: str) -> None:
    st.html(
        f"""<div class="final-hero">
  <div><span class="step">{html.escape(step)}</span>
  <span class="nav">{html.escape(nav)}</span></div>
  <h1>{html.escape(title)}</h1>
  <p class="lead">{md_strong(lead)}</p>
</div>"""
    )


def step_progress(current: int) -> None:
    c = content()
    cells = []
    for i in range(1, 6):
        if i < current:
            kind = "done"
        elif i == current:
            kind = "now"
        else:
            kind = "todo"
        label = f'{i:02d}. {html.escape(c[f"p{i}"]["nav"])}'
        if i == current:
            cells.append(f'<div class="cell {kind}">{label}</div>')
        else:
            cells.append(
                f'<a class="cell {kind}" href="/final-{i}" target="_self">{label}</a>'
            )
    st.html(f'<div class="final-progress">{"".join(cells)}</div>')


def page_label(n: int) -> str:
    c = content()
    return f"{_CIRCLES[n - 1]} {c[f'p{n}']['nav']}"


def stat_card(
    label: str,
    value: str,
    text: str = "",
    tone: str = "blue",
    source: str = "",
    url: str = "",
) -> None:
    border = _TONE_BORDER.get(tone, PALETTE["blue"])
    src_html = ""
    if source:
        if url:
            src_html = (
                f'<div class="source"><a href="{html.escape(url)}" target="_blank" rel="noopener">'
                f"{html.escape(source)}</a></div>"
            )
        else:
            src_html = f'<div class="source">{html.escape(source)}</div>'
    text_html = f'<p class="text">{md_strong(text)}</p>' if text else ""
    value_html = (
        f'<div class="value" style="color:{border}">{html.escape(value)}</div>'
        if value
        else ""
    )
    st.html(
        f"""<div class="final-card" style="border-top-color:{border}">
  <div class="label">{html.escape(label)}</div>
  {value_html}
  {text_html}{src_html}
</div>"""
    )


def paper_card(p: dict) -> None:
    accent = " accent" if "→ 2쪽" in (p.get("limit") or "") else ""
    url = (p.get("url") or "").strip()
    link = (
        f'<a class="more" href="{html.escape(url)}" target="_blank" rel="noopener">원문 보기 →</a>'
        if url
        else ""
    )
    st.html(
        f"""<div class="final-paper{accent}">
  <div class="tag">문제 · {md_strong(p.get("problem", ""))}</div>
  <h3>{html.escape(p.get("title", ""))}</h3>
  <div class="meta">{html.escape(p.get("who", ""))} · {html.escape(p.get("venue", ""))}</div>
  <div class="number">{html.escape(str(p.get("number", "")))}</div>
  <div class="number-label">{html.escape(p.get("number_label", ""))}</div>
  <div class="row"><span class="ico">⚙</span><div><strong>어떻게 풀었나</strong> — {md_strong(p.get("how", ""))}</div></div>
  <div class="row"><span class="ico">✦</span><div><strong>무엇을 찾았나</strong> — {md_strong(p.get("found", ""))}</div></div>
  <div class="row"><span class="ico">!</span><div><strong>남은 한계</strong> — {md_strong(p.get("limit", ""))}</div></div>
  {link}
</div>"""
    )


def paper_cite(text: str, url: str) -> None:
    """원 논문 인용 카드(왼쪽 남색 띠 + 배지)."""
    st.html(
        f"""<div class="final-paper-cite">
  <div class="badge">원 논문</div>
  <a href="{html.escape(url)}" target="_blank" rel="noopener">{md_strong(text)}</a>
</div>"""
    )


def callout(text: str, kind: str = "twist", large: bool = False) -> None:
    badge = {"twist": "반전", "note": "참고", "key": "핵심"}.get(kind, "참고")
    if large and kind == "twist":
        badge = "큰 반전"
    cls = f"{kind} punch" if large else kind
    st.html(
        f'<div class="final-callout {html.escape(cls)}">'
        f'<span class="badge">{badge}</span>{md_strong(text)}</div>'
    )


def section(title: str, text: str = "") -> None:
    body = f"<p>{md_strong(text)}</p>" if text else ""
    st.html(
        f'<div class="final-section"><h2>{html.escape(title)}</h2>{body}</div>'
    )


def compare_table(header: list[str], rows: list[list[str]]) -> None:
    th = "".join(f"<th>{html.escape(h)}</th>" for h in header)
    body = []
    for row in rows:
        tds = "".join(f"<td>{md_strong(str(cell))}</td>" for cell in row)
        body.append(f"<tr>{tds}</tr>")
    st.html(
        f'<table class="final-table"><thead><tr>{th}</tr></thead>'
        f'<tbody>{"".join(body)}</tbody></table>'
    )


def chip_row(words: list[str], highlight: set[str] | frozenset = frozenset()) -> None:
    chips = []
    for w in words:
        cls = "final-chip hot" if w in highlight else "final-chip"
        chips.append(f'<span class="{cls}">{html.escape(w)}</span>')
    st.html(f'<div class="final-chip-row">{"".join(chips)}</div>')


def pager(prev_page: str | None, next_page: str | None) -> None:
    st.html('<div class="final-pager"></div>')
    left, right = st.columns(2)
    with left:
        if prev_page:
            n = int(Path(prev_page).stem.split("_")[-1])
            st.page_link(
                prev_page,
                label=f"이전: {page_label(n)}",
                icon=":material/arrow_back:",
            )
    with right:
        if next_page:
            name = Path(next_page).name
            if name == "final_1.py":
                label = "처음으로"
            else:
                n = int(Path(next_page).stem.split("_")[-1])
                label = f"다음: {page_label(n)}"
            st.page_link(next_page, label=label, icon=":material/arrow_forward:")


def step_cards(steps: list[list[str]]) -> None:
    cols = st.columns(len(steps))
    for i, (name, desc) in enumerate(steps):
        with cols[i]:
            st.html(
                f"""<div class="final-step-card">
  <div class="num">{i + 1}</div>
  <div class="name">{html.escape(name)}</div>
  <div class="desc">{md_strong(desc)}</div>
</div>"""
            )


def topic_card(label: str, keywords: list[str], hot: bool = False) -> None:
    cls = "final-topic hot" if hot else "final-topic"
    chips = []
    for i, w in enumerate(keywords):
        chip_cls = "final-chip hot" if hot and i == 0 else "final-chip"
        chips.append(f'<span class="{chip_cls}">{html.escape(w)}</span>')
    st.html(
        f"""<div class="{cls}">
  <div class="tlabel">{html.escape(label)}</div>
  <div class="final-chip-row">{"".join(chips)}</div>
</div>"""
    )


def proposal_card(
    icon: str,
    title: str,
    text: str,
    link: str,
    tone: str = "blue",
    n: int = 1,
) -> None:
    """제안 카드. material icon은 HTML에 못 넣으므로 번호 원 + 제목을 쓴다."""
    _ = icon  # toml 키는 받되 화면에는 쓰지 않는다.
    border = _TONE_BORDER.get(tone, PALETTE["blue"])
    st.html(
        f"""<div class="final-proposal" style="border-top-color:{border}">
  <div class="head">
    <span class="num" style="background:{border}">{n}</span>
    <span class="title">{html.escape(title)}</span>
  </div>
  <p class="body">{md_strong(text)}</p>
  <div class="basis">근거: {html.escape(link)}</div>
</div>"""
    )


def close_line(n: int, text: str, show_concl: bool = False) -> None:
    badge = '<div class="concl">결론</div>' if show_concl else ""
    st.html(
        f"""<div class="final-close-line">
  <div class="n">{n}</div>
  <div class="body">{badge}{md_strong(text)}</div>
</div>"""
    )


def quote_box(text: str) -> None:
    st.html(f'<div class="final-quote">{md_strong(text)}</div>')
