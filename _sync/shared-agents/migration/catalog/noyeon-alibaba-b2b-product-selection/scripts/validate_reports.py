#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path


REPORT_SCHEMAS = {
    "project_config.json": "project_config.schema.json",
    "source_log.json": "source_log.schema.json",
    "candidate_products.json": "candidate_products.schema.json",
    "trend_report.json": "trend_report.schema.json",
    "competitor_voc.json": "competitor_voc.schema.json",
    "formula_compliance_report.json": "formula_compliance_report.schema.json",
    "product_data.json": "product_data.schema.json",
    "decision_report.json": "decision_report.schema.json",
    "creative_brief.json": "creative_brief.schema.json"
}


def basic_validate(value, schema, path="$"):
    errors = []
    schema_type = schema.get("type")
    allowed = schema_type if isinstance(schema_type, list) else [schema_type] if schema_type else []
    type_map = {
        "object": dict,
        "array": list,
        "string": str,
        "number": (int, float),
        "null": type(None)
    }
    if allowed and not any(isinstance(value, type_map[t]) and not (t == "number" and isinstance(value, bool)) for t in allowed):
        return [f"{path}: expected {allowed}, got {type(value).__name__}"]
    if isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{path}: missing required field '{key}'")
        for key, child in schema.get("properties", {}).items():
            if key in value:
                errors.extend(basic_validate(value[key], child, f"{path}.{key}"))
    elif isinstance(value, list) and "items" in schema:
        for index, item in enumerate(value):
            errors.extend(basic_validate(item, schema["items"], f"{path}[{index}]"))
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: value must be one of {schema['enum']}")
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            errors.append(f"{path}: below minimum {schema['minimum']}")
        if "maximum" in schema and value > schema["maximum"]:
            errors.append(f"{path}: above maximum {schema['maximum']}")
    return errors


def validate(data, schema):
    try:
        import jsonschema
    except ImportError:
        return basic_validate(data, schema)
    validator = jsonschema.Draft7Validator(schema)
    return [f"{'.'.join(str(p) for p in error.path) or '$'}: {error.message}" for error in validator.iter_errors(data)]


def main():
    parser = argparse.ArgumentParser(description="Validate NYXX project JSON reports.")
    parser.add_argument("project_dir", type=Path)
    parser.add_argument("--allow-incomplete", action="store_true")
    args = parser.parse_args()

    schema_dir = Path(__file__).resolve().parent.parent / "references" / "schemas"
    failures = []
    checked = 0
    for report_name, schema_name in REPORT_SCHEMAS.items():
        report_path = args.project_dir / report_name
        if not report_path.exists():
            if not args.allow_incomplete:
                failures.append(f"{report_name}: file not found")
            continue
        try:
            data = json.loads(report_path.read_text(encoding="utf-8"))
            schema = json.loads((schema_dir / schema_name).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            failures.append(f"{report_name}: {exc}")
            continue
        checked += 1
        failures.extend(f"{report_name}: {error}" for error in validate(data, schema))

    if failures:
        print("\n".join(failures), file=sys.stderr)
        raise SystemExit(1)
    print(f"Validated {checked} report(s)")


if __name__ == "__main__":
    main()
