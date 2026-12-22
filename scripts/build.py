"""Build fertilizer use (nitrogen, phosphate, potash) for every country and region since 1961 from FAO's FAOSTAT bulk
files: Fertilizers by Nutrient, plus the cropland area from Land Use.

Kilograms per hectare of cropland: for countries this is FAO's own figure, which leaves out fertilizer spread on
grassland. FAO's regional figures do not, and the 2024 ones do not match its own tonnes and area, so for regions
the script divides tonnes by cropland.

Writes data/fertilizer-use.csv. Standard library only.
Run: python3 scripts/build.py            downloads about 5 MB
     python3 scripts/build.py <folder>   uses zips already in <folder>
"""
import csv
import io
import sys
import urllib.parse
import urllib.request
import zipfile
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://bulks-faostat.fao.org/production/"
FERT = "Inputs_FertilizersNutrient_E_All_Data_(Normalized)"
LAND = "Inputs_LandUse_E_All_Data_(Normalized)"
HEAD = ["Area Code", "Area Code (M49)", "Area", "Item Code", "Item", "Element Code", "Element", "Year Code", "Year",
        "Unit", "Value", "Flag", "Note"]
NUTRIENTS = {"3102": ("nitrogen", "Nutrient nitrogen N (total)"), "3103": ("phosphate", "Nutrient phosphate P2O5 (total)"),
             "3104": ("potash", "Nutrient potash K2O (total)")}
USE, PER_HA = ("5157", "Agricultural Use", "t"), ("5159", "Use per area of cropland", "kg/ha")
FLAGS = {"A": "official", "E": "estimated", "I": "imputed", "P": "provisional", "X": "external"}
# Belgium-Luxembourg, Czechoslovakia, Ethiopia PDR, Serbia and Montenegro, Sudan (former), USSR, Yugoslav SFR,
# each with one of the countries that replaced it
FORMER = {"15": "255", "51": "167", "62": "238", "186": "272", "206": "276", "228": "185", "248": "98"}
CHINA_TOTAL = "351"  # mainland + Hong Kong + Macao + Taiwan, each also listed on its own
CHINA_PARTS = ("41", "96", "128", "214")


def rows(name, folder):
    if folder:
        raw = (Path(folder) / f"{name}.zip").read_bytes()
    else:
        req = urllib.request.Request(BASE + urllib.parse.quote(name, safe="()") + ".zip",
                                     headers={"User-Agent": "DataHub (+https://datahub.io)"})
        raw = urllib.request.urlopen(req, timeout=600).read()
    z = zipfile.ZipFile(io.BytesIO(raw))
    r = csv.DictReader(io.TextIOWrapper(z.open(f"{name}.csv"), encoding="utf-8", newline=""))
    assert [h.strip() for h in r.fieldnames] == HEAD, r.fieldnames
    return r


def num(v):
    s = f"{v:.2f}"
    return s.rstrip("0").rstrip(".")


def area_type(code):
    if int(code) >= 5000 or code == CHINA_TOTAL:
        return "region"
    return "former country" if code in FORMER else "country"


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else None
    with open(ROOT / "scripts" / "m49-iso3.csv", encoding="utf-8") as f:
        iso = {r["m49"]: r["iso3"] for r in csv.DictReader(f)}

    names, m49, use, per_ha, flag = {}, {}, {}, {}, {}
    for r in rows(FERT, folder):
        if r["Element Code"] not in (USE[0], PER_HA[0]) or not r["Value"].strip():
            continue
        code, item, year = r["Area Code"], r["Item Code"], r["Year"]
        want = USE if r["Element Code"] == USE[0] else PER_HA
        assert (r["Element"], r["Unit"]) == want[1:] and r["Item"] == NUTRIENTS[item][1], r
        k, store = (code, year, NUTRIENTS[item][0]), use if want is USE else per_ha
        assert k not in store, k
        store[k] = Decimal(r["Value"])
        assert store[k] >= 0, r
        if want is USE:
            names[code], m49[code], flag[k] = r["Area"], r["Area Code (M49)"].lstrip("'"), FLAGS[r["Flag"]]

    cropland = {}
    for r in rows(LAND, folder):
        if (r["Item Code"], r["Element"]) == ("6620", "Area") and r["Value"].strip():
            assert (r["Item"], r["Unit"]) == ("Cropland", "1000 ha"), r
            cropland[r["Area Code"], r["Year"]] = Decimal(r["Value"]) * 1000

    cols = [n for n, _ in NUTRIENTS.values()]
    keys = sorted({k[:2] for k in use}, key=lambda k: (area_type(k[0]) == "region", names[k[0]], int(k[0]), k[1]))
    out = []
    for k in keys:
        code, year = k
        kind = area_type(code)
        iso3 = iso.get(m49[code], "") if kind == "country" else ""
        assert iso3 or kind != "country", (code, names[code], m49[code])
        t = [use.get((*k, n)) for n in cols]
        ha = cropland.get(k)
        if kind == "region":
            kg = [v * 1000 / ha if v is not None and ha else None for v in t]
        else:  # FAO also gives 0 kg where it has no tonnes; those are left blank
            kg = [per_ha.get((*k, n)) if v is not None else None for n, v in zip(cols, t)]
        total = [sum(x) if None not in x else None for x in (t, kg)]
        out.append({"area": names[code], "iso3": iso3, "area_code": code, "area_type": kind, "year": year,
                    **{f"{n}_tonnes": v for n, v in zip(cols, t)}, "total_tonnes": total[0],
                    **{f"{n}_kg_per_ha": v for n, v in zip(cols, kg)}, "total_kg_per_ha": total[1],
                    "cropland_ha": ha, **{f"{n}_status": flag.get((*k, n), "") for n in cols}})

    # Checks
    years = sorted({r["year"] for r in out})
    assert years == [str(y) for y in range(1961, int(years[-1]) + 1)] and years[-1] >= "2024", years
    countries = {r["area_code"] for r in out if r["area_type"] == "country"}
    assert len(out) > 12500 and len(countries) >= 200, (len(out), len(countries))
    by = {(r["area_code"], r["year"]): r for r in out}
    for y in years:
        for n in cols:  # countries add up to the world, once, with China's total left out
            s = sum(r[f"{n}_tonnes"] or 0 for r in out if r["year"] == y and r["area_type"] != "region")
            w = by["5000", y][f"{n}_tonnes"]
            assert abs(s / w - 1) < Decimal("0.005"), (y, n, s, w)
            china = by[CHINA_TOTAL, y][f"{n}_tonnes"]
            assert abs(sum((by.get((c, y)) or {}).get(f"{n}_tonnes") or 0 for c in CHINA_PARTS) - china) < 2, (y, n)
            if y < "2024":  # our regional division gives FAO's own world figure wherever FAO's is consistent
                assert abs(by["5000", y][f"{n}_kg_per_ha"] / per_ha["5000", y, n] - 1) < Decimal("0.005"), (y, n)
    for old, new in FORMER.items():
        assert not any((old, y) in by and (new, y) in by for y in years), (names[old], names[new])
    # A country's kilograms on cropland should not exceed all its tonnes spread over its cropland
    share = [r["total_kg_per_ha"] * r["cropland_ha"] / 1000 / r["total_tonnes"] for r in out
             if r["area_type"] == "country" and r["total_kg_per_ha"] and (r["total_tonnes"] or 0) > 5000]
    assert sum(s > Decimal("1.05") for s in share) < 0.02 * len(share), "FAO's per-hectare figures and cropland disagree"

    with open(ROOT / "data" / "fertilizer-use.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        for r in out:
            w.writerow({c: num(v) if isinstance(v, Decimal) else "" if v is None else v for c, v in r.items()})
    print(f"{len(out)} rows, {len(countries)} countries and territories, {years[0]}-{years[-1]}")


if __name__ == "__main__":
    main()
