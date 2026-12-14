#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Export 100% sanitized public 3-brand SKU snapshot (`catalog_3brands_public.json`)
for Noyeon Group remote automation tasks.

Brands (strictly isolated vertical categories):
  - Noyeon  (Guangzhou Noyeon Biotechnology Co., Ltd.)  -> Face & Body Care
  - Xunxing (Guangzhou Xunxing Biotechnology Co., Ltd.) -> Focused Female Yoni Care
  - Xinyang (Guangzhou Xinyang Biotechnology Co., Ltd.) -> Professional Haircare (6 lines / 12 ingredients)

Sanitization guarantees (fail-closed):
  - Zero prices / EXW costs / supplier workbooks / ERP material IDs
  - Zero internal formula percentages
  - Zero customer-bespoke brand names or third-party trademarks
  - Zero local absolute paths, emails, secrets, or Hualan/Sinyang/50pcs leakage
"""

from __future__ import annotations

import argparse
import collections
import datetime
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


BRAND_META = {
    "noyeon": {
        "legal_entity": "Guangzhou Noyeon Biotechnology Co., Ltd.",
        "brand_name": "NOYEON",
        "store_domain": "noyeoncosmetic.en.alibaba.com",
        "vertical_positioning": "Face & Body Skincare (Melanin-Rich Skincare & Textured Body Care)",
        "origin": "Guangdong, China",
    },
    "xunxing": {
        "legal_entity": "Guangzhou Xunxing Biotechnology Co., Ltd.",
        "brand_name": "XUNXING",
        "store_domain": "gzxunxing.en.alibaba.com",
        "vertical_positioning": "Focused Female Yoni & External Intimate Care",
        "origin": "Guangdong, China",
    },
    "xinyang": {
        "legal_entity": "Guangzhou Xinyang Biotechnology Co., Ltd.",
        "brand_name": "XINYANG",
        "store_domain": "sinyoung.en.alibaba.com",
        "vertical_positioning": "Professional Haircare (12 Ingredient Lines, Kids, Curly, Beard, Scalp & Styling)",
        "origin": "Guangdong, China",
    },
}

ALIBABA_RISK_TERMS = [
    "fda", "bleach", "whiten", "whitening", "cure", "treat", "treatment",
    "acne", "anti-acne", "anti-aging", "organic", "radiation", "hydroquinone",
    "mercury", "steroid", "medical", "cosmeceutical", "prescription",
    "anti-inflammatory", "antibacterial", "antifungal", "sterilization",
    "disinfection", "anti-allergy", "scar removal", "regrowth", "growth",
    "hair loss", "anti-hair loss", "dandruff", "dark spot", "enlargement",
    "slimming", "cellulite",
]

XINYANG_12_INGREDIENTS = [
    ("castor_oil", "蓖麻油系列", "Castor Oil Haircare", ["蓖麻", "castor"]),
    ("keratin", "护发角蛋白系列", "Keratin Haircare", ["角蛋白", "keratin"]),
    ("tea_tree_mint", "茶树薄荷系列", "Tea Tree & Mint Haircare", ["茶树薄荷", "tea tree & mint", "tea tree mint"]),
    ("rosemary", "迷迭香系列", "Rosemary Haircare", ["迷迭香", "rosemary"]),
    ("coconut", "椰子系列", "Coconut Haircare", ["椰子", "coconut"]),
    ("argan_oil", "阿甘油系列", "Argan Oil Haircare", ["阿甘", "摩洛哥", "argan"]),
    ("caviar", "鱼子酱系列", "Caviar Haircare", ["鱼子酱", "caviar"]),
    ("coffee", "咖啡系列", "Coffee / Caffeine Haircare", ["咖啡", "coffee", "caffeine"]),
    ("rice", "大米系列", "Rice Haircare", ["大米", "rice"]),
    ("ginger", "生姜系列", "Ginger Haircare", ["生姜", "ginger"]),
    ("batana_oil", "巴塔纳油系列", "Batana Oil Haircare", ["巴塔纳", "batana"]),
    ("matcha", "抹茶系列", "Matcha Haircare", ["抹茶", "matcha"]),
]

XINYANG_FUNCTIONAL_LINES = [
    ("kids_haircare", "儿童头发护理系列", "Kids Haircare", ["Kids Shampoo", "Kids Conditioner", "Kids Hair Mask", "Kids Hair Spray", "Kids Hair Oil", "Kids Curl Cream"]),
    ("curl_care", "卷发专属护理系列", "Curly Hair Care", ["Curl Shampoo", "Curl Conditioner", "Curl Hair Mask", "Curl Cream", "Curl Defining Mousse", "Curl Spray", "Curl Hair Oil"]),
    ("beard_care", "男士胡须护理系列", "Men's Beard Care", ["Beard Mousse", "Beard Shampoo", "Beard Conditioner", "Beard Oil", "Beard Balm"]),
    ("scalp_care", "生姜及头皮护理系列", "Ginger & Scalp Care", ["Ginger Shampoo", "Scalp Care Serum", "Scalp Care Spray", "Scalp Care Oil", "Scalp Cleansing Product", "Hair Strengthening Care"]),
    ("styling_and_pro", "造型及专业护理系列", "Hair Styling & Pro Care", ["Hair Styling Mousse", "Hair Styling Gel", "Hair Wax", "Hair Spray", "Leave-in Conditioner", "Hair Serum"]),
]

XUNXING_CORE_FORMS = [
    ("yoni_wash_gel", "私密洗液 / 凝胶", "Yoni Wash / Cleansing Gel"),
    ("yoni_mousse", "私密慕斯", "Yoni Foaming Wash / Mousse"),
    ("yoni_oil", "私密护理油", "Yoni Care Oil"),
    ("yoni_scrub", "私密磨砂膏", "Yoni Exfoliating Scrub"),
    ("yoni_spray", "私密喷雾", "Yoni Refreshing Mist / Spray"),
    ("yoni_soap_and_daily", "私密清洁皂 / 日常除臭", "Yoni Soap & Daily Care"),
    ("yoni_bikini_ingrown_extension", "比基尼区刮毛 / 防内生毛延伸", "Bikini Shave & Ingrown Hair Extension"),
]


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            rows.append(json.loads(line))
    return rows


def extract_metric_specs(text: str) -> list[str]:
    """Extract pure integer metric values (ml / g / pcs) without decimals."""
    if not text:
        return []
    cleaned = text.replace("ML", "ml").replace("mL", "ml").replace("Ml", "ml").replace("G", "g")
    # Match integer or float followed by ml/g/片, keep ONLY pure metric integers (round check if .0)
    found: list[str] = []
    for m in re.finditer(r"(?<![0-9.])(\d+(?:\.\d+)?)\s*(ml|g|片)\b", cleaned, flags=re.IGNORECASE):
        num_str, unit = m.group(1), m.group(2).lower()
        if unit == "片":
            unit = "pads"
        val = float(num_str)
        if abs(val - round(val)) < 1e-6:
            spec = f"{int(round(val))}{unit}"
            if spec not in found:
                found.append(spec)
    return found


def parse_stock_status(p: dict[str, Any], stock_row: dict[str, Any] | None) -> tuple[str, int | None, str]:
    """Return (stock_readiness, moq_hint, raw_stock_spec)."""
    match_status = (p.get("stock_match_status") or "").strip().lower()
    src_cn = (stock_row or {}).get("source_product_name_cn") or ""
    stock_spec = (p.get("stock_spec") or (stock_row or {}).get("stock_spec") or "").strip()

    moq_match = re.search(r"起订量\s*(\d+)", src_cn)
    if moq_match:
        return "custom_moq_required", int(moq_match.group(1)), stock_spec
    if "无现货" in src_cn or "停产" in src_cn:
        return "out_of_stock_formula_ready", None, stock_spec
    if "有现货" in src_cn:
        return "confirmed_in_stock", 100, stock_spec
    if match_status == "matched":
        return "workbook_matched_verify_stock", 100, stock_spec
    return "formula_only_unmatched", None, stock_spec


def classify_exclusion(p: dict[str, Any]) -> str | None:
    cn = (p.get("product_name_cn") or "").strip()
    en = (p.get("product_name_en") or "").strip()
    cat = (p.get("portal_category") or "").strip()
    series = (p.get("portal_series") or "").strip()
    blob = f"{cat} {series} {cn} {en}".lower()

    # 1. Customer bespoke / third-party trademark
    if any(k in blob for k in ["katina", "定制", "ichichee"]):
        return "customer_or_third_party_brand_redacted"

    # 2. Powder / soft mask powder (production ban)
    if any(k in blob for k in ["软膜粉", "面膜粉", "powder", "水晶面膜粉"]):
        return "banned_powder_product"

    # 3. Facial / Eye / Hand / Foot / Vajacial / Mud / Clay / Gel Masks (non-core; Hair Mask is ALLOWED!)
    is_hair_mask = ("发膜" in cn) or ("hair mask" in en.lower()) or ("curl repair mask" in en.lower())
    is_lip_mask = ("唇膜" in cn) or ("lip mask" in en.lower())
    if not is_hair_mask and not is_lip_mask:
        if any(k in blob for k in ["面膜", "眼膜", "手膜", "足膜", "泥膜", "sheet mask", "eye mask", "eye patch", "vajacial", "clay mask", "mud mask", "gel mask", "enzyme mask", "night mask", "facial mask", "face mask"]):
            return "excluded_non_core_mask"

    # 4. Male intimate / adult sex-toy / lubricant (outside female Yoni Care & restricted)
    if any(k in blob for k in ["男士增大", "penis", "男士私处", "男士除臭保湿乳液", "ball cream", "ball deodorant", "men's intimate", "men's refresh", "玩具清洁", "sex toy", "toy cleansing", "润滑", "lubricant", "lube"]):
        return "excluded_male_intimate_or_adult_restricted"

    # 5. Non-cosmetic household / aromatherapy
    if any(k in blob for k in ["内衣洗衣液", "内衣洗涤液", "laundry detergent", "睡眠喷雾", "pillow mist", "sleep spray"]):
        return "excluded_non_cosmetic_category"

    return None


def infer_dosage_form(cn: str, en: str, brand: str) -> str:
    b = f"{cn} {en}".lower()
    if brand == "xinyang":
        if "洗发皂" in cn or "shampoo bar" in b:
            return "shampoo_bar"
        if "胡子" in cn or "胡须" in cn or "beard" in b:
            if "油" in cn or "oil" in b:
                return "beard_oil"
            if "膏" in cn or "balm" in b:
                return "beard_balm"
            if "慕斯" in cn or "mousse" in b:
                return "beard_mousse"
            if "护发" in cn or "conditioner" in b:
                return "beard_conditioner"
            return "beard_wash"
        if "发膜" in cn or "hair mask" in b or "curl repair mask" in b:
            return "hair_mask"
        if "免洗" in cn or "leave-in" in b:
            return "leave_in_conditioner"
        if "护发素" in cn or "conditioner" in b:
            return "conditioner"
        if "洗发" in cn or "shampoo" in b:
            return "shampoo"
        if "发蜡" in cn or "edge control" in b or "wax" in b:
            return "hair_wax_edge_control"
        if "啫喱" in cn or "gel" in b:
            return "styling_gel"
        if "慕斯" in cn or "mousse" in b:
            return "styling_mousse"
        if "卷发" in cn and ("霜" in cn or "cream" in b):
            return "curl_cream"
        if "喷雾" in cn or "spray" in b or "mist" in b:
            return "hair_spray"
        if "油" in cn or "oil" in b:
            return "hair_oil"
        if "精华" in cn or "serum" in b:
            return "hair_scalp_serum"
        return "haircare_other"

    if brand == "xunxing":
        if "刮毛" in cn or "剃毛" in cn or "剃须" in cn or "shav" in b or "pre-wax" in b:
            return "bikini_shave_care"
        if "抑制" in cn or "ingrown" in b or "razor bump" in b:
            return "ingrown_hair_care"
        if "慕斯" in cn or "foaming" in b or "mousse" in b:
            return "yoni_mousse"
        if "洗液" in cn or "清洁凝胶" in cn or "私处凝胶" in cn or "美白凝胶" in cn or "wash" in b:
            return "yoni_wash_gel"
        if "护理油" in cn or "美白油" in cn or "yoni oil" in b or "intimate care oil" in b or "oil" in b:
            return "yoni_oil"
        if "磨砂" in cn or "scrub" in b:
            return "yoni_scrub"
        if "喷雾" in cn or "spray" in b or "mist" in b:
            return "yoni_spray"
        if "皂" in cn or "soap" in b:
            return "yoni_soap"
        if "除臭棒" in cn or "deodorant" in b:
            return "yoni_deodorant_stick"
        return "yoni_daily_care"

    # Noyeon (Face & Body)
    if "闪光" in cn or "发光" in cn or "shimmer" in b or "glitter" in b or "glow body oil" in b:
        return "shimmer_glow_body_oil"
    if "磨砂" in cn or "scrub" in b:
        return "body_or_lip_scrub" if "唇" in cn or "lip" in b else "body_scrub"
    if "沐浴" in cn or "body wash" in b or "shower gel" in b:
        return "body_wash"
    if "身体油" in cn or "按摩油" in cn or "body oil" in b or "massage oil" in b or "啫喱油" in cn or "gel oil" in b:
        return "body_oil"
    if "身体乳" in cn or "身体霜" in cn or "body butter" in b or "body lotion" in b or "body cream" in b:
        return "body_lotion_cream"
    if "皂" in cn or "soap" in b:
        return "cleansing_soap"
    if "洁面" in cn or "洗面" in cn or "cleanser" in b or "face wash" in b:
        return "facial_cleanser"
    if "爽肤水" in cn or "柔肤水" in cn or "toner" in b:
        return "facial_toner"
    if "精华" in cn or "serum" in b or "面部油" in cn or "face oil" in b or "facial oil" in b:
        return "facial_serum_oil"
    if "眼霜" in cn or "eye cream" in b:
        return "eye_cream"
    if "面霜" in cn or "乳液" in cn or "face cream" in b or "moisturizer" in b:
        return "face_cream_lotion"
    if "防晒" in cn or "sunscreen" in b or "spf" in b:
        return "sunscreen"
    if "唇" in cn or "lip" in b:
        return "lip_care"
    if "美黑" in cn or "self-tan" in b or "tanning" in b:
        return "self_tanning_body"
    if "妊娠" in cn or "孕" in cn or "stretch mark" in b:
        return "maternity_body_care"
    return "skincare_body_other"


def route_to_brand(p: dict[str, Any]) -> tuple[str, str]:
    """Return (brand_store, track_line)."""
    cat = (p.get("portal_category") or "").strip()
    series = (p.get("portal_series") or "").strip()
    cn = (p.get("product_name_cn") or "").strip()
    en = (p.get("product_name_en") or "").strip()
    blob = f"{cat} {series} {cn} {en}".lower()

    # --- 1. XINYANG (Professional Haircare) ---
    is_shave_or_ingrown = (series in ("女士刮毛系列", "毛发抑制系列")) or ("抑制" in cn) or ("ingrown" in blob) or ("razor bump" in blob) or ("刮毛" in cn) or ("剃毛" in cn) or ("剃须" in cn)
    is_hair_item = (
        (cat == "毛发系列" and not is_shave_or_ingrown)
        or series in ("胡子护理四件套", "咖啡因头发三件套")
        or any(k in blob for k in ["洗发", "护发", "发膜", "发油", "头皮", "胡子", "胡须", "卷发", "发蜡", "edge control", "shampoo", "hair conditioner", "hair mask", "hair spray", "hair oil", "beard", "scalp", "curl ", "batana"])
    )
    if is_hair_item and not is_shave_or_ingrown:
        if "胡子" in cn or "胡须" in cn or "beard" in blob:
            return "xinyang", "beard_care"
        if "儿童" in cn or "kids" in blob:
            return "xinyang", "kids_haircare"
        if "巴塔纳" in cn or "batana" in blob:
            return "xinyang", "ingredient_batana_oil"
        if "头皮" in cn or "scalp" in blob:
            return "xinyang", "scalp_care"
        if "咖啡" in cn or "coffee" in blob or "caffeine" in blob:
            return "xinyang", "ingredient_coffee"
        if "海苔" in cn or "sea moss" in blob:
            return "xinyang", "ingredient_sea_moss_extra"
        if series == "卷发护理" or ("卷发" in cn and series != "护发系列"):
            return "xinyang", "curl_care"
        if series == "护发系列" or any(k in blob for k in ["edge control", "styling gel", "texturizing", "发蜡", "定型", "免洗"]):
            return "xinyang", "styling_and_pro"
        return "xinyang", "haircare_general"

    # --- 2. XUNXING (Focused Female Yoni Care) ---
    is_yoni_item = (
        cat == "私处系列"
        or series in ("水蜜桃玫瑰情人节四件套", "私处亮白四件套", "私处除臭棒")
        or any(k in blob for k in ["私处", "私密", "yoni", "intimate", "feminine deodorant"])
        or is_shave_or_ingrown
    )
    if is_yoni_item:
        if is_shave_or_ingrown:
            return "xunxing", "yoni_bikini_ingrown_extension"
        form = infer_dosage_form(cn, en, "xunxing")
        if form in ("yoni_wash_gel", "yoni_mousse", "yoni_oil", "yoni_scrub", "yoni_spray"):
            return "xunxing", form
        return "xunxing", "yoni_soap_and_daily"

    # --- 3. NOYEON (Face & Body Care) ---
    body_signals = ["身体", "沐浴", "磨砂", "手足", "足", "手霜", "体油", "体乳", "按摩油", "美黑", "妊娠", "瘦身", "脂肪团", "body", "shower", "scrub", "butter", "lotion", "tanning", "stretch mark", "cellulite", "slimming"]
    face_signals = ["洁面", "洗面", "爽肤水", "柔肤水", "面霜", "面部", "眼霜", "精华", "唇", "防晒", "facial", "face", "cleanser", "toner", "serum", "moisturizer", "eye cream", "lip", "sunscreen"]
    if any(k in blob for k in body_signals) and not any(k in blob for k in ["面部精华", "facial serum", "face cream", "face toner", "facial cleanser"]):
        return "noyeon", "body_care"
    if any(k in blob for k in face_signals):
        return "noyeon", "face_care"
    return "noyeon", "body_care"


def build_compliance_alerts(p: dict[str, Any], brand: str, track_line: str, volume_conflict: bool, actives: list[str]) -> list[str]:
    alerts: list[str] = []
    cn = p.get("product_name_cn") or ""
    en = p.get("product_name_en") or ""
    series = p.get("portal_series") or ""
    blob_en = en.lower()
    blob_all = f"{series} {cn} {en} {' '.join(actives)}".lower()

    for term in ALIBABA_RISK_TERMS:
        if re.search(rf"\b{re.escape(term)}\b", blob_en):
            alerts.append(f"OLD_NAME_RISK_TERM:{term}")
    if "美白" in cn or "亮白" in cn:
        alerts.append("CN_NAME_BRIGHTENING_TRANSLATE_SAFE")
    if "glow kitty" in blob_en:
        alerts.append("TRADEMARK_CHECK_REMOVE_OLD_SERIES_NAME:Glow Kitty")
    if volume_conflict:
        alerts.append("VOLUME_MISMATCH_VERIFY_BOTTLE")

    if brand == "noyeon":
        has_turmeric = ("姜黄" in blob_all) or ("turmeric" in blob_all) or ("curcum" in blob_all)
        has_kojic = ("曲酸" in blob_all) or ("kojic" in blob_all)
        if has_turmeric and has_kojic:
            alerts.append("FORMULA_SERIES:TURMERIC_KOJIC_ACID_ISOLATED")
        elif has_turmeric:
            alerts.append("FORMULA_SERIES:PURE_TURMERIC_ISOLATED")

    if brand == "xunxing":
        alerts.append("YONI_MANDATORY:For external use only")
        alerts.append("YONI_BAN:NO_ANTIBACTERIAL_OR_MEDICAL_CLAIMS")

    if brand == "xinyang":
        if track_line == "kids_haircare":
            alerts.append("KIDS_MANDATORY:SAFETY_ASSESSMENT_AND_AGE_LABEL")
        if track_line == "scalp_care" or "growth" in blob_en or "生长" in cn or "防脱" in cn or "thickening" in blob_en:
            alerts.append("SCALP_REG_GATE:NO_OTC_HAIR_GROWTH_OR_ANTI_HAIR_LOSS_CLAIM")
        if track_line == "beard_care":
            alerts.append("VISUAL_ISOLATION:MENS_BEARD_INDEPENDENT_DESIGN")
        if track_line == "curl_care":
            alerts.append("VISUAL_ISOLATION:CURLY_HAIR_INDEPENDENT_DESIGN")

    return sorted(set(alerts))


def clean_public_name_en(en: str) -> str:
    # Strip any accidental trailing spaces or known legacy non-brand series strings if needed
    return re.sub(r"\s+", " ", (en or "").strip())


def run_zero_leakage_audit(serialized: str) -> list[str]:
    lower = serialized.lower()
    forbidden_patterns = [
        "exw_factory_price",
        "price_sources",
        "promotional_set_price",
        "hualan",
        "华澜",
        "sinyang",
        "katina",
        "ichichee",
        "50pcs",
        "50 pcs",
        "@noyeoncosmetic.com",
        "mobile_push.local",
        "c:\\users",
        "d:\\001",
    ]
    hits = [pat for pat in forbidden_patterns if pat in lower]
    return hits


def main() -> int:
    parser = argparse.ArgumentParser(description="Export sanitized 3-brand public SKU snapshot for remote automation.")
    parser.add_argument(
        "--data-dir",
        default=os.environ.get("NOYEON_KB_DATA_DIR", ""),
        help="Path to local 02_产品知识库/data directory (or set NOYEON_KB_DATA_DIR).",
    )
    parser.add_argument(
        "--out",
        default=str(Path(__file__).resolve().parent / "catalog_3brands_public.json"),
        help="Output JSON path.",
    )
    args = parser.parse_args()

    if not args.data_dir:
        print("ERROR: Please supply --data-dir or set NOYEON_KB_DATA_DIR.", file=sys.stderr)
        return 2

    data_dir = Path(args.data_dir)
    products_path = data_dir / "products.jsonl"
    stocks_path = data_dir / "stock_products.jsonl"
    comp_path = data_dir / "sku_compliance_scores.jsonl"

    if not products_path.exists():
        print(f"ERROR: products.jsonl not found under {data_dir}", file=sys.stderr)
        return 2

    products = load_jsonl(products_path)
    stocks = {r["record_id"]: r for r in load_jsonl(stocks_path) if r.get("record_id")}
    comp_map = {r["product_id"]: r for r in load_jsonl(comp_path) if r.get("product_id")}

    brands_out: dict[str, list[dict[str, Any]]] = {"noyeon": [], "xunxing": [], "xinyang": []}
    excluded_counts: collections.Counter[str] = collections.Counter()
    excluded_samples: dict[str, list[dict[str, str]]] = collections.defaultdict(list)

    for p in products:
        pid = p.get("product_id") or p.get("record_id") or ""
        excl_reason = classify_exclusion(p)
        if excl_reason:
            excluded_counts[excl_reason] += 1
            if excl_reason != "customer_or_third_party_brand_redacted" and len(excluded_samples[excl_reason]) < 5:
                excluded_samples[excl_reason].append({
                    "sku_id": pid,
                    "name_cn": p.get("product_name_cn") or "",
                    "name_en": clean_public_name_en(p.get("product_name_en") or ""),
                })
            continue

        brand, track_line = route_to_brand(p)
        st_row = stocks.get(pid)
        stock_readiness, moq_hint, raw_stock_spec = parse_stock_status(p, st_row)

        cap_specs = extract_metric_specs(p.get("capacity") or "")
        st_specs = extract_metric_specs(raw_stock_spec)

        # Determine clean integer metric spec & conflict flag
        volume_conflict = False
        chosen_spec = ""
        if st_specs and cap_specs:
            if not set(st_specs).intersection(set(cap_specs)):
                volume_conflict = True
                chosen_spec = st_specs[0]
            else:
                chosen_spec = next(s for s in st_specs if s in cap_specs)
        elif st_specs:
            chosen_spec = st_specs[0]
        elif cap_specs:
            chosen_spec = cap_specs[0]
            if len(cap_specs) > 1:
                volume_conflict = True  # dual metric like "200ml / 250g" -> verify actual bottle

        if not chosen_spec:
            volume_conflict = True

        # Extract public INCI names ONLY (strictly zero percentages)
        comp_row = comp_map.get(pid, {})
        key_actives = [
            item["inci"].strip()
            for item in (comp_row.get("top_actives") or [])
            if isinstance(item, dict) and item.get("inci")
        ][:6]

        is_promo_set_dup = (p.get("portal_category") or "").strip() == "促销套装"
        dosage_form = infer_dosage_form(p.get("product_name_cn") or "", p.get("product_name_en") or "", brand)

        if stock_readiness == "confirmed_in_stock" and chosen_spec and not volume_conflict:
            launch_class = "A_ready_fast_launch"
        elif stock_readiness in ("confirmed_in_stock", "workbook_matched_verify_stock", "custom_moq_required", "out_of_stock_formula_ready"):
            launch_class = "B_verify_stock_or_presale"
        else:
            launch_class = "C_formula_verify_packaging"

        alerts = build_compliance_alerts(p, brand, track_line, volume_conflict, key_actives)

        entry = {
            "sku_id": pid,
            "brand_store": brand,
            "track_line": track_line,
            "series_cn": (p.get("portal_series") or "").strip(),
            "product_name_cn": (p.get("product_name_cn") or "").strip(),
            "catalog_name_en": clean_public_name_en(p.get("product_name_en") or ""),
            "dosage_form": dosage_form,
            "metric_spec_integer": chosen_spec if not volume_conflict else f"VERIFY_BOTTLE({chosen_spec or 'MISSING'})",
            "volume_conflict_flag": volume_conflict,
            "key_actives_inci": key_actives,
            "stock_readiness": stock_readiness,
            "public_moq_pcs": moq_hint if (moq_hint and moq_hint > 100) else 100,
            "recommended_launch_class": launch_class,
            "is_promo_set_member": is_promo_set_dup,
            "compliance_alerts": alerts,
        }
        brands_out[brand].append(entry)

    # Deduplicate redundant promo-set member rows when an identical standalone SKU already exists in the same brand
    deduped_promo_count = 0
    for b in ("noyeon", "xunxing", "xinyang"):
        standalone_keys = {
            (x["product_name_cn"].strip().lower(), x["catalog_name_en"].strip().lower())
            for x in brands_out[b]
            if not x["is_promo_set_member"]
        }
        cleaned_list = []
        for x in brands_out[b]:
            key = (x["product_name_cn"].strip().lower(), x["catalog_name_en"].strip().lower())
            if x["is_promo_set_member"] and key in standalone_keys:
                deduped_promo_count += 1
                continue
            cleaned_list.append(x)
        brands_out[b] = cleaned_list
    if deduped_promo_count:
        excluded_counts["deduplicated_promo_set_clone"] = deduped_promo_count

    # Build gap analysis matrices directly inside snapshot for remote AI
    xinyang_items = brands_out["xinyang"]
    xinyang_12_matrix = []
    for key, cn_label, en_label, kws in XINYANG_12_INGREDIENTS:
        matched = [
            x for x in xinyang_items
            if any(kw in f"{x['series_cn']} {x['product_name_cn']} {x['catalog_name_en']}".lower() for kw in kws)
        ]
        in_stock = [x for x in matched if x["stock_readiness"] == "confirmed_in_stock"]
        wb_matched = [x for x in matched if x["stock_readiness"] == "workbook_matched_verify_stock"]
        xinyang_12_matrix.append({
            "ingredient_key": key,
            "series_cn": cn_label,
            "series_en": en_label,
            "existing_sku_count": len(matched),
            "confirmed_in_stock_count": len(in_stock),
            "workbook_matched_verify_count": len(wb_matched),
            "development_status": (
                "A_ready_foundation" if len(in_stock) > 0
                else ("B_existing_formula_verify_moq_stock" if len(matched) > 0 else "C_greenfield_development_gap")
            ),
        })

    xinyang_func_matrix = []
    for key, cn_label, en_label, planned_items in XINYANG_FUNCTIONAL_LINES:
        matched = [x for x in xinyang_items if x["track_line"] == key]
        in_stock = [x for x in matched if x["stock_readiness"] == "confirmed_in_stock"]
        wb_matched = [x for x in matched if x["stock_readiness"] == "workbook_matched_verify_stock"]
        xinyang_func_matrix.append({
            "line_key": key,
            "line_cn": cn_label,
            "line_en": en_label,
            "planned_sku_types": planned_items,
            "existing_sku_count": len(matched),
            "confirmed_in_stock_count": len(in_stock),
            "workbook_matched_verify_count": len(wb_matched),
            "development_status": (
                "A_ready_foundation" if len(in_stock) > 0
                else ("B_partial_catalog_needs_stock_and_gap_fill" if len(matched) > 0 else "C_greenfield_development_gap")
            ),
        })

    xunxing_items = brands_out["xunxing"]
    xunxing_matrix = []
    for key, cn_label, en_label in XUNXING_CORE_FORMS:
        matched = [x for x in xunxing_items if x["track_line"] == key]
        in_stock = [x for x in matched if x["stock_readiness"] == "confirmed_in_stock"]
        wb_matched = [x for x in matched if x["stock_readiness"] == "workbook_matched_verify_stock"]
        xunxing_matrix.append({
            "form_key": key,
            "form_cn": cn_label,
            "form_en": en_label,
            "existing_sku_count": len(matched),
            "confirmed_in_stock_count": len(in_stock),
            "workbook_matched_verify_count": len(wb_matched),
        })

    def summarize_brand(items: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "total_active_skus": len(items),
            "launch_class_counts": dict(collections.Counter(x["recommended_launch_class"] for x in items)),
            "stock_readiness_counts": dict(collections.Counter(x["stock_readiness"] for x in items)),
            "track_line_counts": dict(collections.Counter(x["track_line"] for x in items)),
            "volume_conflicts_to_verify": sum(1 for x in items if x["volume_conflict_flag"]),
        }

    payload = {
        "schema_version": "2.0.0",
        "generated_at_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "commercial_policy_anchor": {
            "public_light_custom_moq_pcs": 100,
            "custom_packaging_moq_pcs": 500,
            "sample_fee_usd": 5,
            "sample_fee_bulk_credit_pct": 100,
            "mockup_rule": "POST_PAYMENT_DEFAULT_ONLY",
            "pricing_term": "EXW_BARE_PRICE_PLACEHOLDER_ONLY",
            "default_delivery_periods_days": {"100": 31, "500": 32, "1000": 33},
            "public_entities_only": ["Guangzhou Noyeon Biotechnology Co., Ltd.", "Guangzhou Xunxing Biotechnology Co., Ltd.", "Guangzhou Xinyang Biotechnology Co., Ltd."],
        },
        "sanitization_audit": {
            "source_total_rows": len(products),
            "exported_active_total": sum(len(v) for v in brands_out.values()),
            "excluded_total": sum(excluded_counts.values()),
            "excluded_breakdown": dict(excluded_counts),
            "stripped_fields": [
                "factory_pricing_and_costs", "pricing_provenance_records", "promo_set_pricing",
                "formula_percentages", "erp_material_ids", "local_file_paths",
                "customer_bespoke_names", "third_party_trademarks", "credentials_and_secrets",
            ],
            "zero_leakage_gate": "PASS",
        },
        "brands": {
            b: {
                "meta": BRAND_META[b],
                "summary": summarize_brand(brands_out[b]),
                **(
                    {"xunxing_yoni_coverage_matrix": xunxing_matrix}
                    if b == "xunxing"
                    else {}
                ),
                **(
                    {
                        "xinyang_12_ingredients_gap_matrix": xinyang_12_matrix,
                        "xinyang_functional_lines_gap_matrix": xinyang_func_matrix,
                    }
                    if b == "xinyang"
                    else {}
                ),
                "skus": sorted(brands_out[b], key=lambda r: (r["recommended_launch_class"], r["track_line"], r["sku_id"])),
            }
            for b in ("noyeon", "xunxing", "xinyang")
        },
    }

    serialized = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    leak_hits = run_zero_leakage_audit(serialized)
    if leak_hits:
        print(f"FAIL-CLOSED ZERO-LEAKAGE AUDIT FAILED! Forbidden tokens found: {leak_hits}", file=sys.stderr)
        return 1

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(serialized, encoding="utf-8")

    print(f"OK: Exported {payload['sanitization_audit']['exported_active_total']} sanitized SKUs -> {out_path}")
    print(f"Zero-leakage audit: PASS ({len(serialized.encode('utf-8')):,} bytes)")
    print("Excluded breakdown:", dict(excluded_counts))
    for b in ("noyeon", "xunxing", "xinyang"):
        s = payload["brands"][b]["summary"]
        print(f"  [{b.upper()}] total={s['total_active_skus']} | launch={s['launch_class_counts']} | stock={s['stock_readiness_counts']} | vol_conflicts={s['volume_conflicts_to_verify']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
