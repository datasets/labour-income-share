"""Build data/labour-income-share.csv from ILOSTAT (archive/raw/, run scripts/fetch.sh first).
    python3 scripts/build.py        (standard library only)

One row per area and year: the labour income share as a percent of GDP (ILO modelled estimates), the area's name,
whether it is a country or an ILO aggregate (codes starting with X), and the observation status (imputed or
model-based extrapolation; empty for values based on national data). Stops on an area code without a name or a
repeated area-year.
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "archive" / "raw"
STATUS = {"": "", "I": "imputed", "M": "model-based extrapolation", "B": "break in series", "U": "unreliable", "A": "adjusted", "R": "real value"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


names = {r["ref_area"]: r["ref_area.label"] for r in csv.DictReader(open(RAW / "areas.csv", encoding="utf-8-sig"))}
out, seen = [], set()
for r in csv.DictReader(open(RAW / "lap.csv", encoding="utf-8-sig")):
    a = r["ref_area"]
    if a not in names:
        fail(f"no name for {a}")
    if (a, r["time"]) in seen:
        fail(f"repeated {a} {r['time']}")
    seen.add((a, r["time"]))
    if r["obs_status"] not in STATUS:
        fail(f"unknown status {r['obs_status']}")
    out.append({"year": r["time"], "ref_area": a, "area": names[a], "kind": "aggregate" if a.startswith("X") else "country",
                "labour_income_share_pct": r["obs_value"], "status": STATUS[r["obs_status"]]})
out.sort(key=lambda r: (r["kind"], r["area"], r["year"]))
with open(ROOT / "data" / "labour-income-share.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(out)
print(f"data/labour-income-share.csv: {len(out)} rows, {len({r['ref_area'] for r in out if r['kind']=='country'})} countries, {min(r['year'] for r in out)}-{max(r['year'] for r in out)}")
