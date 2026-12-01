"""
Verifies that data/rest_areas.json exactly matches the original CSV source.
Exits 0 if no mismatches, 1 otherwise.
"""
import csv
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).parent
SRC_CSV = ROOT / "data" / "raw" / "휴게소현황_20260828.csv"
OUT_JSON = ROOT / "data" / "rest_areas.json"


def load_csv():
    rows = []
    with open(SRC_CSV, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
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
    if not OUT_JSON.exists():
        sys.exit(f"생성 파일 없음: {OUT_JSON} — build.py를 먼저 실행하세요")

    csv_rows = load_csv()
    with open(OUT_JSON, encoding="utf-8") as f:
        json_data = json.load(f)
    json_rows = json_data["items"]

    mismatches = []

    if len(csv_rows) != len(json_rows):
        mismatches.append(f"행 수 불일치: 원본={len(csv_rows)}, 생성={len(json_rows)}")
    else:
        for i, (c, j) in enumerate(zip(csv_rows, json_rows), 1):
            for field in ("no", "name", "route", "type"):
                if c[field] != j[field]:
                    mismatches.append(
                        f"행 {i} [{field}]: 원본={c[field]!r}, 생성={j[field]!r}"
                    )

    print(f"원본: {len(csv_rows)}행")
    print(f"생성: {len(json_rows)}행")
    print(f"불일치: {len(mismatches)}건")

    if mismatches:
        for m in mismatches:
            print(f"  ✗ {m}")
        sys.exit(1)
    else:
        print("검증 통과: 모든 행과 값이 일치합니다.")


if __name__ == "__main__":
    main()
