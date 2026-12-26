"""Read one pre-isolated WeWrite summary and emit scoped candidates only."""
import argparse
import json
from pathlib import Path


def shortlist(data, scope, value):
    rows = data["patterns"]
    if not isinstance(rows, list) or not value.strip() or scope not in ("content_type", "persona", "framework"):
        raise ValueError("需要明确的局部范围和 patterns 数组")
    result = []
    for row in rows:
        if not isinstance(row, dict) or row.get("scope") != scope or row.get("scope_value") != value:
            continue
        count = row.get("occurrences")
        if type(count) is not int or count < 1:
            continue
        if not all(isinstance(row.get(k), str) and row[k].strip() for k in ("key", "rule")):
            continue
        result.append({k: row[k] for k in ("key", "rule", "occurrences")})
    return {"scope": scope, "value": value, "candidates_only": sorted(
        result, key=lambda item: -item["occurrences"])}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("summary", type=Path)
    parser.add_argument("--scope", required=True)
    parser.add_argument("--value", required=True)
    args = parser.parse_args()
    try:
        data = json.loads(args.summary.read_text(encoding="utf-8"))
        print(json.dumps(shortlist(data, args.scope, args.value), ensure_ascii=False))
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))
