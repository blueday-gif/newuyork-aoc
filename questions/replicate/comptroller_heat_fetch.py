"""311 난방·온수 신고(2019-10 ~ 2026-10)와 HPD 난방·온수 위반을 NYC Open Data에서 받는다.

- 311: erm2-nwe9, complaint_type = 'HEAT/HOT WATER'
- HPD 위반: wvxf-dwi5, 위반 문구에 27-2029(난방) 또는 27-2031(온수)
결과는 external/heat_311_history.parquet, external/hpd_heat_violations_history.parquet
"""
import io
import os
import json
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

import pandas as pd

# 기본은 G 드라이브 안의 사본(집·회사 PC 공통). 환경 변수 NY311_EXT가 있으면 그것을 쓴다.
EXT = Path(os.environ.get("NY311_EXT", Path(__file__).resolve().parents[2] / "local_data" / "ny311" / "external"))
PAGE = 50000


def fetch(dataset, select, where, order):
    """키 값으로 넘기며 받는다($offset은 뒤로 갈수록 느려진다). order는 숫자 키 열 이름."""
    frames, offset, last = [], 0, None
    while True:
        # 키 열이 문자열 형식이라 따옴표로 비교한다. 정렬과 비교가 같은 기준(문자열)이라 빠짐·중복이 없다.
        w = where if last is None else f"({where}) and {order} > '{last}'"
        q = {"$select": select, "$where": w, "$order": order, "$limit": PAGE}
        url = f"https://data.cityofnewyork.us/resource/{dataset}.csv?" + urllib.parse.urlencode(q)
        for attempt in range(5):
            try:
                with urllib.request.urlopen(url, timeout=300) as r:
                    df = pd.read_csv(io.BytesIO(r.read()), dtype=str)
                break
            except Exception as e:  # 일시 오류는 다시 시도
                print("retry", attempt, e, flush=True)
                time.sleep(10 * (attempt + 1))
        else:
            sys.exit(f"failed at offset {offset}")
        frames.append(df)
        offset += len(df)
        if len(df):
            last = str(df[order].iloc[-1])  # 서버가 정렬한 순서의 마지막 값
        print(dataset, offset, flush=True)
        if len(df) < PAGE:
            break
    return pd.concat(frames, ignore_index=True), url


def save(name, df, url, period):
    df.to_parquet(EXT / f"{name}.parquet", index=False)
    meta = {"name": name, "url": url, "period": period, "rows": len(df),
            "fetched_at": datetime.now().strftime("%Y-%m-%d %H:%M")}
    (EXT / f"{name}.meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    start, end = "2019-10-01T00:00:00", "2026-10-31T23:59:59"
    period = "2019-10-01~2026-10-31"
    if not (EXT / "heat_311_history.parquet").exists():
        df, url = fetch("erm2-nwe9", "unique_key,created_date,closed_date,bbl,borough,incident_address,descriptor",
                        f"complaint_type='HEAT/HOT WATER' and created_date between '{start}' and '{end}'",
                        "unique_key")
        save("heat_311_history", df, url, period)
    if not (EXT / "hpd_heat_violations_history.parquet").exists():
        df, url = fetch("wvxf-dwi5", "violationid,bbl,class,inspectiondate,novdescription",
                        f"inspectiondate between '{start}' and '{end}' and "
                        "(novdescription like '%27-2029%' or novdescription like '%27-2031%')",
                        "violationid")
        save("hpd_heat_violations_history", df, url, period)
