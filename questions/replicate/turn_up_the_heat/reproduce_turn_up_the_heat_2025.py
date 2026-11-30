#!/usr/bin/env python3
"""
NYC Comptroller (2025) 'Turn Up the Heat: 2025 Update' Reproduction Script
Data sources: NYC Open Data (HPD Socrata APIs)
- ygpa-z7cr: HPD Housing Maintenance Code Complaints and Problems
- wvxf-dwi5: HPD Housing Maintenance Code Violations
- 59kj-x8nc: HPD Housing Litigations
- mdbu-nrqn: HPD Open Market Order (OMO) Charges (ERP)
- sbnd-xujn: HPD Handyman Work Order (HWO) Charges (ERP)
- h4mf-f24e: Buildings Selected for the Heat Sensor Program (HSP)
"""

import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

UA = "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"

# 저장 위치: 저장소 밖 G 드라이브(local_data는 git 제외). 원자료 캐시는 local_data, 결과 CSV는 저장소 안 out/.
ROOT = Path(__file__).resolve().parents[3]
BASE_DIR = ROOT / "local_data" / "ny311" / "external" / "hpd_turn_up_the_heat"
OUT_DIR = ROOT / "questions" / "replicate" / "out" / "turn_up_the_heat"
CACHE_DIR = BASE_DIR / "intermediate" / "hpd_cache"
CACHE_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)

# 7 Heat Seasons covered in Turn Up the Heat: 2025 Update (2017-18 through 2023-24)
# Heat season y runs from Oct 1 of year y through May 31 of year y+1
SEASONS = [2017, 2018, 2019, 2020, 2021, 2022, 2023]


def fetch_socrata(dataset_id: str, params: dict, cache_name: str, paginate: bool = True) -> list:
    cache_path = CACHE_DIR / f"{cache_name}.json"
    if cache_path.exists():
        with open(cache_path, "r", encoding="utf-8") as f:
            return json.load(f)

    all_rows = []
    limit = 50000
    offset = 0
    while True:
        p = dict(params)
        if paginate:
            p["$limit"] = limit
            p["$offset"] = offset
        url = f"https://data.cityofnewyork.us/resource/{dataset_id}.json?{urllib.parse.urlencode(p)}"
        for attempt in range(5):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=90) as resp:
                    batch = json.loads(resp.read().decode("utf-8"))
                break
            except Exception as e:
                if attempt == 4:
                    raise RuntimeError(f"Failed {cache_name} offset={offset}: {e}") from e
                time.sleep(3 * (attempt + 1))

        all_rows.extend(batch)
        if not paginate or len(batch) < limit:
            break
        offset += limit
        time.sleep(0.3)

    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(all_rows, f)
    return all_rows


def load_complaints() -> pd.DataFrame:
    records = []
    for y in SEASONS:
        start = f"{y}-10-01T00:00:00"
        end = f"{y+1}-06-01T00:00:00"
        params = {
            "$select": "building_id, count(*) as problem_cnt, count(distinct complaint_id) as complaint_cnt",
            "$where": (
                "major_category='HEAT/HOT WATER' "
                "AND problem_code IN ('NO HEAT','NO HEAT AND NO HOT WATER') "
                f"AND received_date >= '{start}' AND received_date < '{end}' "
                "AND building_id IS NOT NULL"
            ),
            "$group": "building_id",
            "$order": "building_id",
        }
        rows = fetch_socrata("ygpa-z7cr", params, f"complaints_{y}")
        print(f"  [Complaints {y}-{y+1}] {len(rows):,} buildings")
        for r in rows:
            records.append(
                {
                    "building_id": str(r["building_id"]),
                    "season": y,
                    "problem_cnt": int(r["problem_cnt"]),
                    "complaint_cnt": int(r["complaint_cnt"]),
                }
            )
    return pd.DataFrame(records)


def load_violations() -> pd.DataFrame:
    records = []
    for y in SEASONS:
        start = f"{y}-10-01T00:00:00"
        end = f"{y+1}-06-01T00:00:00"
        params = {
            "$select": "buildingid, count(*) as viol_cnt",
            "$where": (
                "ordernumber IN ('664','666','964','966') "
                f"AND approveddate >= '{start}' AND approveddate < '{end}' "
                "AND buildingid IS NOT NULL"
            ),
            "$group": "buildingid",
            "$order": "buildingid",
        }
        rows = fetch_socrata("wvxf-dwi5", params, f"violations_{y}")
        print(f"  [Violations {y}-{y+1}] {len(rows):,} buildings")
        for r in rows:
            records.append(
                {
                    "building_id": str(r["buildingid"]),
                    "season": y,
                    "viol_cnt": int(r["viol_cnt"]),
                }
            )
    return pd.DataFrame(records)


def load_litigations() -> pd.DataFrame:
    records = []
    for y in SEASONS:
        start = f"{y}-10-01T00:00:00"
        end = f"{y+1}-06-01T00:00:00"
        params = {
            "$select": "buildingid, count(*) as lit_cnt",
            "$where": (
                "casetype='Heat and Hot Water' "
                f"AND caseopendate >= '{start}' AND caseopendate < '{end}' "
                "AND buildingid IS NOT NULL"
            ),
            "$group": "buildingid",
            "$order": "buildingid",
        }
        rows = fetch_socrata("59kj-x8nc", params, f"litigations_{y}")
        print(f"  [Litigations {y}-{y+1}] {len(rows):,} buildings")
        for r in rows:
            records.append(
                {
                    "building_id": str(r["buildingid"]),
                    "season": y,
                    "lit_cnt": int(r["lit_cnt"]),
                }
            )
    return pd.DataFrame(records)


def load_erp() -> pd.DataFrame:
    records = []
    for y in SEASONS:
        start = f"{y}-10-01T00:00:00"
        end = f"{y+1}-06-01T00:00:00"
        # OMO (private vendor)
        omo = fetch_socrata(
            "mdbu-nrqn",
            {
                "$select": "buildingid, count(*) as cnt",
                "$where": f"worktypegeneral='HEAT' AND omocreatedate >= '{start}' AND omocreatedate < '{end}' AND buildingid IS NOT NULL",
                "$group": "buildingid",
                "$order": "buildingid",
            },
            f"omo_{y}",
        )
        # HWO (HPD staff)
        hwo = fetch_socrata(
            "sbnd-xujn",
            {
                "$select": "buildingid, count(*) as cnt",
                "$where": f"worktypegeneral='HEAT' AND hwocreatedate >= '{start}' AND hwocreatedate < '{end}' AND buildingid IS NOT NULL",
                "$group": "buildingid",
                "$order": "buildingid",
            },
            f"hwo_{y}",
        )
        counts = {}
        for r in omo:
            b = str(r["buildingid"])
            counts[b] = counts.get(b, 0) + int(r["cnt"])
        for r in hwo:
            b = str(r["buildingid"])
            counts[b] = counts.get(b, 0) + int(r["cnt"])
        print(f"  [ERP {y}-{y+1}] {len(counts):,} buildings")
        for b, c in counts.items():
            records.append({"building_id": b, "season": y, "erp_cnt": c})
    return pd.DataFrame(records)


def load_heat_sensors() -> pd.DataFrame:
    rows = fetch_socrata("h4mf-f24e", {"$order": "program_start_date,building_id"}, "heat_sensors", paginate=False)
    df = pd.DataFrame(rows)
    df["building_id"] = df["building_id"].astype(str)
    df["start_year"] = pd.to_datetime(df["program_start_date"]).dt.year
    print(f"  [Heat Sensor Program] {len(df):,} total rows, cohorts: {df['start_year'].value_counts().sort_index().to_dict()}")
    return df


def main():
    print("=== 1. Fetching NYC Open Data (2017-18 to 2023-24 Heat Seasons) ===")
    comp = load_complaints()
    viol = load_violations()
    lit = load_litigations()
    erp = load_erp()
    hsp = load_heat_sensors()

    # Build building x season panel (all buildings appearing in any dataset)
    all_bldgs = sorted(
        set(comp["building_id"])
        | set(viol["building_id"])
        | set(lit["building_id"])
        | set(erp["building_id"])
        | set(hsp["building_id"])
    )
    panel = pd.MultiIndex.from_product([all_bldgs, SEASONS], names=["building_id", "season"]).to_frame(index=False)
    panel = panel.merge(comp, on=["building_id", "season"], how="left")
    panel = panel.merge(viol, on=["building_id", "season"], how="left")
    panel = panel.merge(lit, on=["building_id", "season"], how="left")
    panel = panel.merge(erp, on=["building_id", "season"], how="left")
    for col in ["problem_cnt", "complaint_cnt", "viol_cnt", "lit_cnt", "erp_cnt"]:
        panel[col] = panel[col].fillna(0).astype(int)

    # Mark Heat Sensor Program cohorts (2020 and 2022 are active within 2017-2023 seasons)
    hsp_2020_2022 = hsp[hsp["start_year"].isin([2020, 2022])].drop_duplicates("building_id")
    hsp_map = dict(zip(hsp_2020_2022["building_id"], hsp_2020_2022["start_year"]))
    panel["hsp_cohort"] = panel["building_id"].map(hsp_map)
    panel["has_hsp"] = panel["hsp_cohort"].notna() & (panel["season"] >= panel["hsp_cohort"])

    # --- PART A: Season-level summary ---
    print("\n=== 2. Season-Level Trends & Conversion Rate ===")
    season_df = (
        panel.groupby("season")
        .agg(
            complaints=("complaint_cnt", "sum"),
            problems=("problem_cnt", "sum"),
            buildings_with_comp=("complaint_cnt", lambda s: (s > 0).sum()),
            violations=("viol_cnt", "sum"),
            litigations=("lit_cnt", "sum"),
            erp_orders=("erp_cnt", "sum"),
        )
        .reset_index()
    )
    season_df["conv_rate_pct"] = (season_df["violations"] / season_df["complaints"] * 100).round(2)
    print(season_df.to_string(index=False))

    avg_17_21 = season_df[season_df["season"] <= 2021]["complaints"].mean()
    avg_22_23 = season_df[season_df["season"] >= 2022]["complaints"].mean()
    print(f"  Avg annual complaints 2017-2021: {avg_17_21:,.0f} | 2022-2023: {avg_22_23:,.0f} ({(avg_22_23/avg_17_21-1)*100:+.1f}%)")
    print(f"  Overall 7-yr conversion rate: {season_df['violations'].sum()/season_df['complaints'].sum()*100:.2f}%")

    # --- PART B: Persistent Buildings (>5 complaints EVERY heat season) ---
    print("\n=== 3. Persistent Heat Complaint Buildings (>5/season) ===")
    for metric_col, label in [("complaint_cnt", "distinct complaint_id"), ("problem_cnt", "problem rows")]:
        piv = panel.pivot(index="building_id", columns="season", values=metric_col)
        p5_mask = (piv[[2017, 2018, 2019, 2020, 2021]] > 5).all(axis=1)
        p7_mask = p5_mask & (piv[[2022, 2023]] > 5).all(axis=1)
        b5 = set(piv.index[p5_mask])
        b7 = set(piv.index[p7_mask])
        print(f"  [{label}] 2017-2021 (5yr >5/yr): {len(b5):,} | Still >5 in 2022-23 (7yr): {len(b7):,} ({len(b7)/len(b5)*100:.1f}%)")

        if metric_col == "complaint_cnt":
            b7_panel = panel[panel["building_id"].isin(b7)]
            b7_agg = (
                b7_panel.groupby("building_id")
                .agg(
                    total_complaints=("complaint_cnt", "sum"),
                    total_violations=("viol_cnt", "sum"),
                    total_litigations=("lit_cnt", "sum"),
                    total_erp=("erp_cnt", "sum"),
                    ever_hsp=("has_hsp", "any"),
                )
                .reset_index()
            )
            b7_agg["any_intervention"] = (
                (b7_agg["total_violations"] > 0)
                | (b7_agg["total_litigations"] > 0)
                | (b7_agg["total_erp"] > 0)
                | b7_agg["ever_hsp"]
            )
            no_int = (~b7_agg["any_intervention"]).sum()
            no_viol = (b7_agg["total_violations"] == 0).sum()
            print(f"    -> 7yr persistent buildings with 0 ANY HPD intervention: {no_int:,} / {len(b7_agg):,} ({no_int/len(b7_agg)*100:.1f}%)")
            print(f"    -> 7yr persistent buildings with 0 violations:           {no_viol:,} / {len(b7_agg):,} ({no_viol/len(b7_agg)*100:.1f}%)")
            b7_agg.to_csv(OUT_DIR / "persistent_buildings_7yr.csv", index=False)

    # --- PART C: Simple Before/After Intervention Effects (Comptroller Method) ---
    print("\n=== 4. Simple Before/After Intervention Effectiveness (Season t -> t+1) ===")
    panel_sorted = panel.sort_values(["building_id", "season"]).copy()
    panel_sorted["next_complaints"] = panel_sorted.groupby("building_id")["complaint_cnt"].shift(-1)

    PERIODS = [
        ("2017-2020 (t->t+1)", [2017, 2018, 2019, 2020]),
        ("2021-2022 (t->t+1)", [2021, 2022]),
        ("All 2017-2022", [2017, 2018, 2019, 2020, 2021, 2022]),
    ]
    int_results = []
    for col, name in [("viol_cnt", "Violations"), ("lit_cnt", "Litigation"), ("erp_cnt", "ERP (OMO+HWO)")]:
        for period_name, seasons_list in PERIODS:
            sub = panel_sorted[(panel_sorted["season"].isin(seasons_list)) & (panel_sorted[col] > 0) & (panel_sorted["next_complaints"].notna())]
            mean_t = sub["complaint_cnt"].mean()
            mean_next = sub["next_complaints"].mean()
            med_t = sub["complaint_cnt"].median()
            med_next = sub["next_complaints"].median()
            pct_mean = (mean_next - mean_t) / mean_t * 100
            pct_med = (med_next - med_t) / med_t * 100 if med_t > 0 else np.nan
            print(
                f"  {name:15s} | {period_name:18s} | n={len(sub):6,d} | "
                f"mean: {mean_t:5.1f} -> {mean_next:5.1f} ({pct_mean:+5.1f}%) | "
                f"med: {med_t:4.1f} -> {med_next:4.1f} ({pct_med:+5.1f}%)"
            )
            int_results.append({
                "intervention": name, "period": period_name, "n_bldg_seasons": len(sub),
                "mean_before": round(mean_t, 2), "mean_after": round(mean_next, 2), "mean_change_pct": round(pct_mean, 1),
                "median_before": round(med_t, 2), "median_after": round(med_next, 2),
            })

    # Heat Sensor Program Before/After (2020 cohort: pre=2017-2019, post=2020-2023; 2022 cohort: pre=2019-2021, post=2022-2023)
    print("\n=== 5. Heat Sensor Program (Simple Before/After vs Matched Control DiD) ===")
    piv_c = panel.pivot(index="building_id", columns="season", values="complaint_cnt")
    did_rows = []
    for cohort_yr, pre_yrs, post_yrs in [
        (2020, [2017, 2018, 2019], [2020, 2021]),
        (2022, [2019, 2020, 2021], [2022, 2023]),
    ]:
        treated_ids = set(hsp[hsp["start_year"] == cohort_yr]["building_id"]) & set(piv_c.index)
        pre_mean_all = piv_c[pre_yrs].mean(axis=1)
        post_mean_all = piv_c[post_yrs].mean(axis=1)

        t_pre = pre_mean_all.loc[list(treated_ids)]
        t_post = post_mean_all.loc[list(treated_ids)]
        simple_drop = (t_post.mean() - t_pre.mean()) / t_pre.mean() * 100

        # Build 1:1 nearest-neighbor matched control group (never in HSP, closest pre-period mean)
        control_pool = pre_mean_all.drop(index=list(set(hsp["building_id"]) & set(piv_c.index)), errors="ignore")
        control_pool = control_pool[control_pool > 0]
        used_controls = set()
        matched_ctrl_ids = []
        for bid, val in t_pre.items():
            avail = control_pool.drop(index=list(used_controls), errors="ignore")
            best_cid = (avail - val).abs().idxmin()
            used_controls.add(best_cid)
            matched_ctrl_ids.append(best_cid)

        c_pre = pre_mean_all.loc[matched_ctrl_ids]
        c_post = post_mean_all.loc[matched_ctrl_ids]
        ctrl_drop = (c_post.mean() - c_pre.mean()) / c_pre.mean() * 100
        did_net_pct = simple_drop - ctrl_drop

        print(
            f"  HSP Cohort {cohort_yr} (n={len(treated_ids)}): "
            f"Treated {t_pre.mean():.1f} -> {t_post.mean():.1f} ({simple_drop:+.1f}%) | "
            f"Matched Control {c_pre.mean():.1f} -> {c_post.mean():.1f} ({ctrl_drop:+.1f}%) | "
            f"DiD Net Effect: {did_net_pct:+.1f}%p"
        )
        did_rows.append({
            "cohort": cohort_yr, "n_buildings": len(treated_ids),
            "treated_pre_mean": round(t_pre.mean(), 2), "treated_post_mean": round(t_post.mean(), 2),
            "treated_change_pct": round(simple_drop, 1),
            "control_pre_mean": round(c_pre.mean(), 2), "control_post_mean": round(c_post.mean(), 2),
            "control_change_pct": round(ctrl_drop, 1),
            "did_net_effect_pctp": round(did_net_pct, 1),
        })

    # Combined 2020+2022 cohort simple before/after (next-year / post-2yr)
    pd.DataFrame(int_results).to_csv(OUT_DIR / "intervention_before_after.csv", index=False)
    pd.DataFrame(did_rows).to_csv(OUT_DIR / "heat_sensor_did.csv", index=False)
    season_df.to_csv(OUT_DIR / "season_summary.csv", index=False)
    print("\nSaved CSV outputs to:", OUT_DIR)


if __name__ == "__main__":
    main()
