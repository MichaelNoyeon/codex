#!/usr/bin/env python3
import argparse
import json
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path


def slugify(value):
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or f"selection-{datetime.now().strftime('%Y%m%d-%H%M%S')}"


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Initialize a NYXX product selection project.")
    parser.add_argument("--name", required=True)
    parser.add_argument("--market", required=True)
    parser.add_argument("--buyer", required=True)
    parser.add_argument("--mode", choices=["standard", "field"], default="standard")
    parser.add_argument("--scope", default="")
    parser.add_argument("--priority-direction", default=None)
    parser.add_argument("--output-root", type=Path, default=Path.home() / "Desktop" / "Accio_Selection")
    args = parser.parse_args()

    project_slug = slugify(args.name)
    project_dir = args.output_root.expanduser().resolve() / project_slug
    project_dir.mkdir(parents=True, exist_ok=False)
    (project_dir / "images").mkdir()

    created_at = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    config = {
        "project_name": args.name,
        "project_slug": project_slug,
        "created_at": created_at,
        "mode": args.mode,
        "target_market": args.market,
        "target_buyer": args.buyer,
        "research_scope": args.scope,
        "priority_direction": args.priority_direction,
        "existing_resources": [],
        "constraints": [],
        "assumptions": []
    }
    write_json(project_dir / "project_config.json", config)
    write_json(project_dir / "source_log.json", {
        "project_name": args.name,
        "sources": [],
        "verified_facts": [],
        "assumptions": [],
        "data_gaps": []
    })
    template_dir = Path(__file__).resolve().parent.parent / "assets" / "project-templates"
    for template_name in ("final_opportunity_report.md", "creative_brief.md"):
        shutil.copy2(template_dir / template_name, project_dir / template_name)
    print(project_dir)


if __name__ == "__main__":
    main()
