#!/usr/bin/env python3
import argparse
import json
from pathlib import Path


LIMITS = {
    "market_opportunity": 25,
    "competitive_differentiation": 20,
    "profit_execution": 25,
    "store_fit": 20,
    "visual_expression": 10
}


def main():
    parser = argparse.ArgumentParser(description="Calculate the NYXX five-dimension decision grade.")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    data = json.loads(args.input.read_text(encoding="utf-8"))
    scores = data.get("score_breakdown", {})
    errors = []
    normalized = {}
    for key, maximum in LIMITS.items():
        value = scores.get(key)
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            errors.append(f"{key} must be a number")
            continue
        if value < 0 or value > maximum:
            errors.append(f"{key} must be between 0 and {maximum}")
        normalized[key] = value
    if errors:
        raise SystemExit("; ".join(errors))

    total = round(sum(normalized.values()), 2)
    hard_blockers = data.get("hard_blockers", [])
    downgrade_reasons = list(data.get("downgrade_reasons", []))
    critical_cost_gap = bool(data.get("critical_cost_gap", False))

    if hard_blockers:
        grade = "C"
        downgrade_reasons.append("存在重大且未缓解的硬性风险")
    elif total >= 80:
        grade = "A"
    elif total >= 65:
        grade = "B"
    else:
        grade = "C"

    if grade == "A" and critical_cost_gap:
        grade = "B"
        downgrade_reasons.append("关键成本数据缺失，利润尚无法确认")

    priority = {"A": "high", "B": "medium", "C": "low"}[grade]
    result = {
        "product_name": data.get("product_name", ""),
        "final_grade": grade,
        "final_score": total,
        "score_breakdown": normalized,
        "hard_blockers": hard_blockers,
        "downgrade_reasons": list(dict.fromkeys(downgrade_reasons)),
        "decision_reason": data.get("decision_reason", ""),
        "top_3_advantages": data.get("top_3_advantages", [])[:3],
        "top_3_risks": data.get("top_3_risks", [])[:3],
        "suggested_action": data.get("suggested_action", ""),
        "priority_level": priority,
        "confidence_level": data.get("confidence_level", "low"),
        "data_gaps": data.get("data_gaps", [])
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{grade} {total}")


if __name__ == "__main__":
    main()
