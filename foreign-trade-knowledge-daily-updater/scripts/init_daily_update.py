"""
Initialize daily knowledge update folders and blank files.

Usage:
python init_daily_update.py --base "D:\codex\04_knowledge_base\foreign_trade_sales"
"""
from pathlib import Path
from datetime import date
import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", default=r"D:\codex\04_knowledge_base\foreign_trade_sales")
    args = parser.parse_args()

    today = date.today().isoformat()
    yyyy, mm, dd = today.split("-")
    base = Path(args.base)

    paths = [
        base / "00_index",
        base / "01_daily_brief" / yyyy / mm,
        base / "02_knowledge_cards" / yyyy / mm,
        base / "03_sop_library",
        base / "04_script_library",
        base / "05_prompt_library",
        base / "06_noyeon_application",
        base / "07_sources_raw",
        base / "08_logs",
        base / "09_employee_sharing" / yyyy / mm,
        base / "input" / "daily_sources" / today,
    ]
    for p in paths:
        p.mkdir(parents=True, exist_ok=True)

    brief = base / "01_daily_brief" / yyyy / mm / f"{today}_一页纸快报.md"
    cards = base / "02_knowledge_cards" / yyyy / mm / f"{today}_knowledge_cards.md"
    employee_brief = base / "09_employee_sharing" / yyyy / mm / f"{today}_员工学习简报.md"
    source_index = base / "00_index" / "source_index.csv"
    tag_index = base / "00_index" / "tag_index.csv"
    log = base / "08_logs" / "update_log.md"

    if not brief.exists():
        brief.write_text(f"# 外贸销售方法知识库：一页纸快报\n\n日期：{today}\n\n## 今日新增来源\n\n## 今日核心洞察\n\n## 今日可执行 SOP\n\n## 今日可复制英文话术\n\n## 今日对 Noyeon 的应用\n\n## 风险与待核验\n", encoding="utf-8")

    if not cards.exists():
        cards.write_text(f"# {today} Knowledge Cards\n\n", encoding="utf-8")

    if not employee_brief.exists():
        employee_brief.write_text(
            f"# {today} 外贸销售与美妆行业员工学习简报\n\n"
            "## 今天最值得学的 3 点\n\n"
            "1.\n2.\n3.\n\n"
            "## 客户背景调查\n\n"
            "## 客户跟进\n\n"
            "## 美妆个护行业动态\n\n"
            "## Alibaba / Facebook / Instagram 应用\n\n"
            "## 可复制英文话术\n\n"
            "## 今天请执行\n\n"
            "1.\n2.\n3.\n",
            encoding="utf-8",
        )

    if not source_index.exists():
        source_index.write_text("date,platform,account_or_author,title,link,category,priority,verification,status,notes\n", encoding="utf-8-sig")

    if not tag_index.exists():
        tag_index.write_text("tag,module,card_id,description\n", encoding="utf-8-sig")

    with log.open("a", encoding="utf-8") as f:
        f.write(f"\n## {today}\n- Initialized daily update files.\n")

    print("Initialized:")
    print(brief)
    print(cards)
    print(employee_brief)
    print(source_index)
    print(tag_index)
    print(log)

if __name__ == "__main__":
    main()
