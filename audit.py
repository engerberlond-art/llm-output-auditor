import json
import sys
from pathlib import Path


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def audit_item(item: dict, rules: dict) -> dict:
    issues = []

    required_fields = rules.get("required_fields", [])
    for field in required_fields:
        if field not in item or item[field] is None or str(item[field]).strip() == "":
            issues.append(f"Missing or empty required field: '{field}'")

    response_val = item.get("response", "")
    response_str = (
        json.dumps(response_val, ensure_ascii=False)
        if isinstance(response_val, (dict, list))
        else str(response_val)
    )

    if rules.get("require_valid_json_response", False):
        if isinstance(response_val, str):
            try:
                json.loads(response_val)
            except json.JSONDecodeError:
                issues.append("Response is not valid JSON")

    words = [w for w in response_str.strip().split() if w]
    word_count = len(words)
    min_words = rules.get("min_words", 0)
    max_words = rules.get("max_words", 10**9)

    if word_count < min_words:
        issues.append(f"Word count ({word_count}) is below minimum ({min_words})")
    if word_count > max_words:
        issues.append(f"Word count ({word_count}) exceeds maximum ({max_words})")

    lower_resp = response_str.lower()
    for phrase in rules.get("forbidden_phrases", []):
        if phrase.lower() in lower_resp:
            issues.append(f"Found forbidden phrase: '{phrase}'")

    return {
        "id": item.get("id", "unknown"),
        "passed": len(issues) == 0,
        "word_count": word_count,
        "issues": issues,
    }


def main():
    base_dir = Path(__file__).resolve().parent
    rules_path = base_dir / "rules.json"
    data_path = Path(sys.argv[1]) if len(sys.argv) > 1 else base_dir / "data" / "sample_outputs.json"
    report_path = base_dir / "audit_report.json"

    rules = load_json(rules_path)
    items = load_json(data_path)

    if not isinstance(items, list):
        raise ValueError("Input data file must contain a JSON list of records.")

    results = [audit_item(entry, rules) for entry in items]
    passed_count = sum(1 for r in results if r["passed"])
    total_count = len(results)

    report = {
        "total_items": total_count,
        "passed_items": passed_count,
        "failed_items": total_count - passed_count,
        "pass_rate": round((passed_count / total_count) * 100, 2) if total_count else 0.0,
        "results": results,
    }

    with report_path.open("w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    print(f"Audited {total_count} items | Passed: {passed_count} | Failed: {total_count - passed_count}")
    print(f"Report saved to: {report_path}")


if __name__ == "__main__":
    main()
