"""최종 발표 5쪽 렌더링·숫자 대조."""
import tomllib
from pathlib import Path

import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

QDIR = Path(__file__).resolve().parents[1]
APP = QDIR / "app.py"
FDIR = QDIR / "data" / "final"
CONTENT = QDIR / "content" / "final_talk.toml"


@pytest.mark.parametrize("n", [1, 2, 3, 4, 5])
def test_final_pages_render(n):
    at = AppTest.from_file(str(APP), default_timeout=60)
    at.run()
    at.switch_page(f"app_pages/final_{n}.py")
    at.run()
    assert not at.exception


def test_funnel_counts():
    df = pd.read_csv(FDIR / "gangdong" / "funnel.csv", encoding="utf-8-sig")
    assert list(df["count"].astype(int)) == [82941, 50985, 14995, 1503, 21]


def test_paper_keywords():
    df = pd.read_csv(FDIR / "gangdong" / "paper_keywords.csv", encoding="utf-8-sig")
    t2 = df[(df["table"] == "Table 2") & (df["keyword"] == "공사")]
    t4 = df[(df["table"] == "Table 4") & (df["keyword"] == "명칭")]
    assert int(t2["count"].iloc[0]) == 23416
    assert int(t4["count"].iloc[0]) == 1127


def test_heat_chronic():
    df = pd.read_csv(FDIR / "heat_chronic.csv", encoding="utf-8-sig")
    vals = pd.to_numeric(df["value"], errors="coerce").dropna().astype(int)
    assert 1121 in set(vals)
    assert 947 in set(vals)


def test_heat_seasons_bounds():
    df = pd.read_csv(FDIR / "heat_seasons.csv", encoding="utf-8-sig")
    assert len(df) == 6
    assert df["list_share_days"].between(0.18, 0.22).all()


def test_ramphal_gap_points():
    df = pd.read_csv(FDIR / "ramphal_gap_by_year.csv", encoding="utf-8-sig")
    g = df.set_index("year")["gap"]
    assert float(g.loc[2010]) == pytest.approx(1.40, abs=0.01)
    assert float(g.loc[2019]) == pytest.approx(2.36, abs=0.01)
    assert float(g.loc[2020]) == pytest.approx(3.05, abs=0.01)


def test_seoul_noise_growth():
    df = pd.read_csv(FDIR / "seoul_noise_growth.csv", encoding="utf-8-sig")
    sub = df[df["item"] == "소음진동 민원"]
    q1 = float(sub.loc[sub["group"].str.startswith("Q1"), "growth_pct"].iloc[0])
    q4 = float(sub.loc[sub["group"].str.startswith("Q4"), "growth_pct"].iloc[0])
    assert q1 == pytest.approx(12.7)
    assert q4 == pytest.approx(27.5)


def test_final_talk_papers():
    data = tomllib.loads(CONTENT.read_text(encoding="utf-8"))
    papers = data["p1"]["papers"]
    assert len(papers) == 6
    required = ("problem", "title", "who", "how", "found", "limit", "number")
    for p in papers:
        for key in required:
            assert key in p and str(p[key]).strip(), f"missing {key} in {p.get('key')}"


def test_page2_metric_947():
    at = AppTest.from_file(str(APP), default_timeout=60)
    at.run()
    at.switch_page("app_pages/final_2.py")
    at.run()
    assert not at.exception
    values = [str(m.value) for m in at.metric]
    assert "947곳" in values
