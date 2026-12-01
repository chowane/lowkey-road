"""
Reads data/raw/휴게소현황_20260828.csv (한국도로공사, 출처: data.go.kr 15164198)
and writes data/rest_areas.json with cleaned data for embedding in index.html.
"""
import csv
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).parent
SRC_CSV = ROOT / "data" / "raw" / "휴게소현황_20260828.csv"
OUT_JSON = ROOT / "data" / "rest_areas.json"

META = {
    "source": "한국도로공사",
    "dataset": "한국도로공사_휴게소 현황_20260828",
    "url": "https://www.data.go.kr/data/15164198/fileData.do",
    "license": "이용허락범위 제한 없음",
    "license_url": "https://www.data.go.kr/ugs/selectPortalPolicyView.do",
    "basis_date": "2026-08-28",
}


def load_csv():
    rows = []
    with open(SRC_CSV, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append({
                "no": int(row["구분"].strip()),
                "name": row["휴게소명"].strip(),
                "route": row["노선명"].strip(),
                "type": row["유형"].strip(),
            })
    return rows


def main():
    if not SRC_CSV.exists():
        sys.exit(f"원본 파일 없음: {SRC_CSV}")

    items = load_csv()
    routes = sorted({r["route"] for r in items})

    out = {**META, "count": len(items), "routes": routes, "items": items}
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    print(f"출력: {OUT_JSON}")
    print(f"총 휴게소: {len(items)}개")
    print(f"노선 수: {len(routes)}개")
    print(f"기준일: {META['basis_date']}")
    print(f"출처: {META['source']} ({META['url']})")
    print(f"이용허락: {META['license']} ({META['license_url']})")


if __name__ == "__main__":
    main()
