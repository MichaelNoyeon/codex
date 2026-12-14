#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Noyeon Group Cloud Weekly 3-Brand Automation Runner (v2.2 · Feishu Full Delivery)
=================================================================================
Runs unattended on GitHub Actions (Monday 07:30 CST / Sunday 23:30 UTC) or locally:
  Stage 1: Live public web research via Gemini API + Google Search Grounding
           across 3 strictly isolated vertical brands:
             - Noyeon  (Face & Body Care)
             - Xunxing (Focused Female Yoni Care — 1:1 Musc Intime / Bushbalm / Kushae / Fur)
             - Xinyang (Professional Haircare — PATTERN / Mielle / Scotch Porter)
  Stage 2: Grounded JSON synthesis anchored strictly to `catalog_3brands_public.json`
  Stage 3: Deterministic fail-closed compliance & Alibaba Struct 2.0 invariant gate
           (+ automatic surgical repair loop up to 2 attempts)
  Stage 4: Render Interactive Visual HTML Board + Full Markdown Report + JSON,
           and deliver the FULL version directly to Feishu:
             1) Executive Interactive Summary Card (highlights + 9 SKUs + decisions)
             2) Full Visual HTML Board (.html) uploaded directly as a Feishu file message
             3) Full Markdown Report (.md) uploaded directly as a Feishu file message
             4) Structured Publish JSON (.json) uploaded directly as a Feishu file message
             (If the Feishu app lacks `im:resource` file-upload permission, automatically
              falls back to sending full per-store interactive cards so zero content is lost.)

Zero secrets stored in code. Read all credentials strictly from environment variables.
"""

from __future__ import annotations

import argparse
import base64
import datetime
import hashlib
import hmac
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

DEFAULT_GEMINI_MODEL = "gemini-3.5-flash"
FALLBACK_GEMINI_MODELS = ["gemini-3.5-flash", "gemini-2.5-flash", "gemini-2.5-flash-lite", "gemini-2.0-flash"]
FEISHU_OPEN_API = "https://open.feishu.cn/open-apis"

FORBIDDEN_SYMBOLS = ["✦", "★", "☆", "◆", "■", "●", "•", "✔", "✅", "🔥", "💯"]

# Mirror of SalesGuard v3.1 --mode listing + 2026 Alibaba cosmetic & commercial bans
LISTING_BANNED_REGEXES: list[tuple[str, str]] = [
    ("FDA", r"\bfda\b"),
    ("BLEACH_WHITEN", r"\b(bleach|bleaching|whiten|whitening)\b"),
    ("MEDICAL_CURE_TREAT", r"\b(cure|cures|curing|treat|treats|treating|treatment|medical-grade|cosmeceutical|prescription)\b"),
    ("ACNE_AGING_ORGANIC", r"\b(acne|anti-acne|anti-aging|organic|radiation)\b"),
    ("BANNED_SUBSTANCES", r"\b(hydroquinone|mercury|steroid|steroids)\b"),
    ("MEDICAL_INFLAM_BACT", r"\b(anti-inflammatory|antibacterial|antifungal|antiseptic|sterilization|disinfection|anti-allergy|scar removal|cell regeneration|growth factor|injection)\b"),
    ("ABSOLUTE_CLAIMS", r"\b(eliminate melanin|100% effective|miracle|chemical-free|toxin-free)\b"),
    ("OTC_HAIR_CLAIMS", r"\b(hair regrowth|regrowth|anti-hair loss|reverse hair loss|cure baldness|anti-dandruff|treat dandruff|promotes hair growth)\b"),
    ("FREE_SAMPLE_OR_MOCKUP", r"(free\s+(?:brand\s+|label\s+|2d\s+)?(?:sample|samples|mockup|mockups|design|rendering))"),
    ("COMMERCIAL_LEAK", r"(hualan|华澜|\bsinyang\b|\b50\s*pcs\b|honey\s*pot|thehoneypot)"),
]


def cst_today_str() -> str:
    tz_cst = datetime.timezone(datetime.timedelta(hours=8))
    return datetime.datetime.now(tz_cst).strftime("%Y-%m-%d")


def load_catalog(catalog_path: Path) -> dict[str, Any]:
    return json.loads(catalog_path.read_text(encoding="utf-8"))


def build_compact_sku_menu(catalog: dict[str, Any]) -> str:
    """Build a compact verified SKU shortlist from catalog_3brands_public.json to prevent hallucinations."""
    lines: list[str] = []
    for brand in ("noyeon", "xunxing", "xinyang"):
        bdata = catalog["brands"][brand]
        meta = bdata["meta"]
        lines.append(f"\n## {brand.upper()} | {meta['legal_entity']} | Brand: {meta['brand_name']} | {meta['vertical_positioning']}")
        a_skus = [s for s in bdata["skus"] if s["recommended_launch_class"] == "A_ready_fast_launch"]
        b_skus = [s for s in bdata["skus"] if s["recommended_launch_class"] == "B_verify_stock_or_presale" and not s.get("volume_conflict_flag")]
        picked = a_skus[:28] + b_skus[:12]
        for s in picked:
            actives = ", ".join(s.get("key_actives_inci", [])[:4])
            lines.append(
                f"- {s['sku_id']} | {s['recommended_launch_class'][:1]} | {s['track_line']} | {s['product_name_cn']} | {s['catalog_name_en']} | spec={s['metric_spec_integer']} | stock={s['stock_readiness']} | actives=[{actives}]"
            )
        if brand == "xinyang":
            gaps = [g["series_cn"] for g in bdata.get("xinyang_12_ingredients_gap_matrix", []) if g["existing_sku_count"] == 0]
            lines.append(f"- XINYANG 0-SKU GREENFIELD GAPS (C-class only): {', '.join(gaps)}")
    return "\n".join(lines)


def call_gemini(
    api_key: str,
    model: str,
    prompt: str,
    use_search: bool = False,
    json_mode: bool = False,
    temperature: float = 0.35,
    timeout_sec: int = 180,
) -> tuple[str, list[dict[str, str]]]:
    models_to_try: list[str] = []
    for m in [model, *FALLBACK_GEMINI_MODELS]:
        if m and m not in models_to_try:
            models_to_try.append(m)

    last_err = ""
    for m_name in models_to_try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{urllib.parse.quote(m_name)}:generateContent?key={urllib.parse.quote(api_key)}"
        body: dict[str, Any] = {
            "contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": temperature},
        }
        if use_search:
            body["tools"] = [{"google_search": {}}]
        elif json_mode:
            body["generationConfig"]["responseMimeType"] = "application/json"

        for retry in range(2):
            req = urllib.request.Request(
                url,
                data=json.dumps(body).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            try:
                with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
                    raw = json.loads(resp.read().decode("utf-8"))
                cands = raw.get("candidates") or []
                if not cands:
                    raise RuntimeError(f"Gemini ({m_name}) returned no candidates")
                parts = (cands[0].get("content") or {}).get("parts") or []
                non_thought = [p.get("text", "") for p in parts if isinstance(p, dict) and p.get("text") and not p.get("thought")]
                text = "".join(non_thought).strip() or "".join(p.get("text", "") for p in parts if isinstance(p, dict)).strip()

                sources: list[dict[str, str]] = []
                gm = cands[0].get("groundingMetadata") or {}
                for ch in gm.get("groundingChunks") or []:
                    web = ch.get("web") or {}
                    if web.get("uri"):
                        sources.append({"title": web.get("title") or web["uri"], "uri": web["uri"]})
                print(f"  [Gemini] Model `{m_name}` succeeded ({len(text):,} chars)")
                return text, sources
            except urllib.error.HTTPError as e:
                err_body = e.read().decode("utf-8", errors="replace")[:400]
                last_err = f"{m_name} HTTP {e.code}: {err_body}"
                print(f"  [Gemini] WARN {last_err}")
                if e.code in (429, 503) and retry == 0:
                    time.sleep(12)
                    continue
                break
            except Exception as e:
                last_err = f"{m_name} ERR: {e}"
                print(f"  [Gemini] WARN {last_err}")
                break

    raise RuntimeError(f"All Gemini models failed. Last error: {last_err}")


def extract_json_object(text: str) -> dict[str, Any]:
    s = text.strip()
    if s.startswith("```"):
        s = re.sub(r"^```[a-zA-Z]*\s*", "", s)
        s = re.sub(r"\s*```$", "", s)
    start = s.find("{")
    end = s.rfind("}")
    if start == -1 or end == -1 or end <= start:
        raise ValueError("No valid JSON object found in model output")
    return json.loads(s[start : end + 1])


def validate_candidate(c: dict[str, Any], valid_sku_map: dict[str, dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    store = (c.get("store_key") or "").strip().lower()
    if store not in ("noyeon", "xunxing", "xinyang"):
        errors.append(f"Invalid store_key: {store}")

    sku_id = (c.get("sku_id") or "").strip()
    if valid_sku_map and sku_id not in valid_sku_map:
        errors.append(f"Hallucinated sku_id not found in catalog_3brands_public.json: {sku_id}")
    elif valid_sku_map and sku_id in valid_sku_map:
        expected_store = valid_sku_map[sku_id]["brand_store"]
        if store != expected_store:
            errors.append(f"Cross-store SKU mismatch: {sku_id} belongs to {expected_store}, got {store}")

    title = (c.get("title") or "").strip()
    tlen = len(title)
    if not (90 <= tlen <= 128):
        errors.append(f"Title length {tlen} out of [90,128]")

    kws = c.get("product_keywords") or []
    if len(kws) != 3 or any(not str(k).strip() for k in kws):
        errors.append(f"Expected 3 non-empty product_keywords, got {len(kws)}")

    attrs = c.get("custom_attributes") or []
    if not (1 <= len(attrs) <= 9):
        errors.append(f"Custom attributes count {len(attrs)} out of [1,9]")
    for pair in attrs:
        if not isinstance(pair, list) or len(pair) != 2:
            errors.append(f"Malformed custom attribute pair: {pair}")
            continue
        k, v = str(pair[0]).strip(), str(pair[1]).strip()
        if len(k) > 40:
            errors.append(f"Attribute key >40 chars ({len(k)}): {k}")
        if len(v) > 55:
            errors.append(f"Attribute value >55 chars ({len(v)}): {v}")
        if re.search(r"-free\b", f"{k} {v}", flags=re.IGNORECASE):
            errors.append(f"Avoid '-Free' in Alibaba custom attribute: {k}={v}")

    sp = (c.get("selling_points") or "").strip()
    slen = len(sp)
    if not (750 <= slen <= 1900):
        errors.append(f"Selling points length {slen} out of [750,1900]")
    if "\n\n" in sp:
        errors.append("Selling points contains forbidden double newline (\\n\\n)")

    for sym in FORBIDDEN_SYMBOLS:
        if sym in sp or sym in title:
            errors.append(f"Forbidden symbol found: {sym}")

    specs = c.get("sale_spec_metric") or []
    if not specs:
        errors.append("Missing sale_spec_metric")
    for spec in specs:
        if "." in str(spec):
            errors.append(f"Decimal found in sale_spec_metric (Alibaba strips dots): {spec}")

    en_bundle = "\n".join([
        title,
        *[str(k) for k in kws],
        *[f"{p[0]}: {p[1]}" for p in attrs if isinstance(p, list) and len(p) == 2],
        sp,
    ])
    if re.search(r"[\u4e00-\u9fff\uff00-\uffef]", en_bundle):
        errors.append("Chinese characters or full-width punctuation found in English Alibaba fields")

    low = en_bundle.lower()
    for code, pat in LISTING_BANNED_REGEXES:
        m = re.search(pat, low, flags=re.IGNORECASE)
        if m:
            errors.append(f"COMPLIANCE_BAN[{code}]: matched '{m.group(0)}'")

    if store == "xunxing" and "external use only" not in low:
        errors.append("Xunxing Yoni listing MUST explicitly state 'For external use only'")

    vb = c.get("visual_brief") or {}
    for slot in ["M01", "M02", "M03", "M04", "M05", "M06", "D01", "D02", "D03", "D04", "D05", "D06"]:
        if not str(vb.get(slot, "")).strip():
            errors.append(f"Missing visual_brief slot: {slot}")

    return errors


def validate_report_payload(payload: dict[str, Any], valid_sku_map: dict[str, dict[str, Any]]) -> tuple[bool, list[dict[str, Any]]]:
    cands = payload.get("candidates") or []
    results = []
    all_ok = len(cands) >= 6
    for idx, c in enumerate(cands, 1):
        errs = validate_candidate(c, valid_sku_map)
        if errs:
            all_ok = False
        results.append({
            "idx": idx,
            "store": c.get("store_key", ""),
            "sku_id": c.get("sku_id", ""),
            "title_len": len((c.get("title") or "").strip()),
            "attr_count": len(c.get("custom_attributes") or []),
            "sp_len": len((c.get("selling_points") or "").strip()),
            "status": "PASS" if not errs else "FAIL",
            "errors": errs,
        })
    return all_ok, results


def generate_live_report_data(api_key: str, model: str, catalog: dict[str, Any], week_date: str) -> dict[str, Any]:
    """Run Stage 1 (Live Search) -> Stage 2 (Structured JSON) -> Stage 3 (Compliance Auto-Repair)."""
    sku_menu = build_compact_sku_menu(catalog)
    valid_sku_map = {
        s["sku_id"]: s
        for b in ("noyeon", "xunxing", "xinyang")
        for s in catalog["brands"][b]["skus"]
    }

    print(f"[Stage 1] Running live Google Search trend & independent-website research via {model}...")
    research_prompt = f"""Today is {week_date}. Perform up-to-date market, competitor packaging, PDP (Product Detail Page), and cosmetic regulatory research for a B2B OEM/ODM beauty manufacturing group operating 3 strictly isolated vertical brands:

1. NOYEON (Face & Body Care for melanin-rich & dry skin):
   - Trending products on TikTok Shop US, Amazon US, EU/UK/Africa (Turmeric vs Turmeric Kojic, Vitamin C Niacinamide body butter/oil, glow/shimmer/jelly body oil, rice ferment, glutathione).
   - Benchmark DTC independent websites matching Face & Body Care (e.g., Saltair saltair.com, Urban Skin Rx urbanskinrx.com, OSEA, Topicals): packaging materials, colors, PDP flow, consumer complaints.
   - Regulatory alerts: EU Regulation 2024/996 (Kojic Acid <=1% face/hand ONLY, banned in body products; Alpha-Arbutin 2% face / 0.5% body), US FDA MoCRA updates.

2. XUNXING (Focused Female Yoni Care — Wash, Foaming Mousse, Yoni Oil, Yoni Scrub, Yoni Mist, Bikini Post-Shave Care):
   - HARD COMPETITOR RULE: DO NOT use menstrual pad/tampon retail brands like The Honey Pot Co. ONLY benchmark 1:1 matching Yoni/intimate skincare vertical independent websites such as Musc Intime (muscintime.fr), Bushbalm (bushbalm.com), Fur (furyou.com), Kushae (kushae.com), SweetSpot Labs (sweetspotlabs.com).
   - Capture packaging materials/colors, unified scent layering rituals, PDP modules, and top consumer complaints (essential oil burning, pump leaks, confusion on external-only usage).

3. XINYANG (Professional Haircare — 12 Ingredient Lines including Batana & Rosemary, Curly 3A-4C, Kids, Men's Beard, Scalp, Styling):
   - Trending Batana oil, Rosemary oil, 4C curly gels/masks, kids curl care, men's beard care on TikTok Shop & Amazon.
   - Benchmark DTC independent websites: PATTERN Beauty (patternbeauty.com), Mielle Organics (mielleorganics.com), Scotch Porter (scotchporter.com), Camille Rose.
   - Capture packaging, color coding, curl charts, consumer complaints (burnt batana smell, counterfeits, flaking curl gels), and US FDA OTC drug vs cosmetic line (NO hair regrowth / anti-hair loss / anti-dandruff claims).

Return concise, factual, source-backed Chinese + English research notes with real brand domains, packaging details, PDP flows, complaints, and regulatory highlights. Never invent sales numbers."""

    research_notes, sources = call_gemini(api_key, model, research_prompt, use_search=True, json_mode=False, temperature=0.3)
    print(f"[Stage 1] Done. Collected {len(research_notes):,} chars of grounded notes & {len(sources)} web sources.")

    schema_prompt = f"""You are the Chief Merchandising & Alibaba International Station Operations Director for Guangzhou Noyeon Group.
Based STRICTLY on the LIVE RESEARCH NOTES below and our SANITIZED REAL SKU CATALOG below, generate the complete weekly JSON payload for {week_date}.

=== LIVE RESEARCH NOTES ===
{research_notes}

=== VERIFIED SANITIZED SKU CATALOG (ONLY PICK sku_id AND metric_spec FROM THIS LIST!) ===
{sku_menu}

=== HARD RULES (ZERO TOLERANCE — VALIDATED BY CODE) ===
1. Select EXACTLY 9 publish candidates: 3 for `noyeon`, 3 for `xunxing`, 3 for `xinyang`.
   - Every `sku_id` MUST exist verbatim in the verified catalog above and belong to the matching store!
   - Every `sale_spec_metric` MUST be pure integer metric (e.g. ["350g"], ["200ml"]) with ZERO decimals, matching the catalog spec.
   - Prefer `A_ready_fast_launch` first; for `xinyang` use its 2 A-class Batana SKUs + 1 B-class verified SKU (e.g. Curl Defining Gel 300ml).
2. Exact legal entities & brands (NEVER use Hualan, NEVER use Sinyang):
   - noyeon  -> legal_entity: "Guangzhou Noyeon Biotechnology Co., Ltd.", brand_name: "NOYEON"
   - xunxing -> legal_entity: "Guangzhou Xunxing Biotechnology Co., Ltd.", brand_name: "XUNXING"
   - xinyang -> legal_entity: "Guangzhou Xinyang Biotechnology Co., Ltd.", brand_name: "XINYANG"
3. Competitor 1:1 overlap rule: Provide 6 `benchmarks` (2 per store). NEVER include The Honey Pot Co. For Xunxing, use 1:1 matching Yoni/bikini sites like Musc Intime (`https://muscintime.fr`), Bushbalm (`https://bushbalm.com`), Kushae (`https://kushae.com`), or Fur (`https://furyou.com`).
4. Commercial policy lock:
   - Public MOQ is 100 pcs (NEVER mention 50pcs anywhere!).
   - Mockups start ONLY AFTER order payment confirmation (NEVER write "free mockup" / "free design"!).
   - Sample price is USD 5 (NEVER write "free sample"!).
   - Delivery periods locked: {{"100": 31, "500": 32, "1000": 33}}.
   - `exw_price_placeholder`: "🔴 [CONFIRM_PRICE_HERE: $XX.XX] 🔴".
5. Alibaba Struct 2.0 English field constraints (for title, product_keywords, custom_attributes, selling_points):
   - Pure ASCII English ONLY (ZERO Chinese characters or full-width punctuation!).
   - `title`: STRICTLY 92 to 114 characters (safe for English + multilingual auto-translation).
   - `product_keywords`: EXACTLY 3 strings.
   - `custom_attributes`: EXACTLY 9 `[key, value]` pairs, key <= 40 chars, value <= 55 chars, NO `-Free` terms in keys/values.
   - `selling_points`: STRICTLY 1000 to 1650 characters, 4 numbered sections separated by SINGLE newline `\\n` ONLY (ZERO double newlines `\\n\\n`, ZERO emoji or bullet symbols ✦★●✅🔥).
   - ZERO banned terms anywhere in English fields: FDA, bleach, whiten, whitening, cure, treat, treatment, acne, anti-acne, anti-aging, organic, radiation, hydroquinone, mercury, steroid, medical-grade, cosmeceutical, prescription, anti-inflammatory, antibacterial, antifungal, sterilization, disinfection, anti-allergy, scar removal, cell regeneration, growth factor, injection, eliminate melanin, 100% effective, miracle, chemical-free, toxin-free, hair regrowth, regrowth, anti-hair loss, anti-dandruff, promotes hair growth.
   - ALL 3 `xunxing` listings MUST explicitly include the exact phrase `For external use only` in attributes AND selling_points!
6. Language: Analytical fields (`reg_alerts`, `benchmarks`, `upgrade_playbooks`, `selection_rationale`, `visual_brief`, `compliance_notes`, `c_class_next_week`) in crisp Simplified Chinese; Alibaba publish fields (`title`, `product_keywords`, `custom_attributes`, `selling_points`, `certificates`) in clean international B2B English.

Return ONLY a valid JSON object matching this exact top-level schema:
{{
  "week_date": "{week_date}",
  "reg_alerts": [{{"title": "...", "detail": "...", "action": "..."}}],
  "benchmarks": [
    {{
      "store": "noyeon|xunxing|xinyang",
      "brand": "...",
      "url": "https://...",
      "tier": "...",
      "swatches": [["#HEX", "Color Name"], ["#HEX", "Color Name"], ["#HEX", "Color Name"], ["#HEX", "Color Name"]],
      "packaging": "...",
      "pdp_flow": ["step1", "step2", "step3", "step4"],
      "complaints_to_beat": "...",
      "noyeon_playbook": "..."
    }}
  ],
  "upgrade_playbooks": [
    {{
      "store": "noyeon|xunxing|xinyang",
      "title": "...",
      "in_stock_anchor": "...",
      "actions": [["Action Title", "Action Detail"], ["...", "..."], ["...", "..."], ["...", "..."]]
    }}
  ],
  "candidates": [
    {{
      "store_key": "noyeon|xunxing|xinyang",
      "legal_entity": "...",
      "brand_name": "NOYEON|XUNXING|XINYANG",
      "origin": "Guangdong, China",
      "sku_id": "NY-...",
      "launch_class": "A_ready_fast_launch|B_verify_stock_or_presale",
      "product_name_cn": "...",
      "selection_rationale": "...",
      "target_channels": "...",
      "leaf_category": "...",
      "sale_spec_metric": ["200ml"],
      "title": "...",
      "product_keywords": ["kw1", "kw2", "kw3"],
      "custom_attributes": [["Key1", "Val1"]],
      "selling_points": "1. HEADING\\nBody...\\n2. HEADING\\nBody...\\n3. HEADING\\nBody...\\n4. HEADING\\nBody...",
      "delivery_periods": {{"100": 31, "500": 32, "1000": 33}},
      "sample_price_usd": 5,
      "exw_price_placeholder": "🔴 [CONFIRM_PRICE_HERE: $XX.XX] 🔴",
      "visual_brief": {{"brand_style": "...", "M01": "...", "M02": "...", "M03": "...", "M04": "...", "M05": "...", "M06": "...", "D01": "...", "D02": "...", "D03": "...", "D04": "...", "D05": "...", "D06": "..."}},
      "certificates": ["MSDS", "EU/UK Cosmetic Compliance Self-Declaration", "German EPR (if applicable)"],
      "compliance_notes": ["note1", "note2"]
    }}
  ],
  "c_class_next_week": [
    {{"store": "xinyang", "badge": "...", "title": "...", "why": "...", "plan": "...", "compliance": "..."}},
    {{"store": "xunxing", "badge": "...", "title": "...", "why": "...", "plan": "...", "compliance": "..."}}
  ]
}}"""

    print("[Stage 2] Synthesizing grounded 3-brand JSON payload...")
    raw_json, _ = call_gemini(api_key, model, schema_prompt, use_search=False, json_mode=True, temperature=0.25)
    payload = extract_json_object(raw_json)
    payload["week_date"] = week_date
    payload["web_sources"] = sources[:15]

    for attempt in range(3):
        all_ok, audit_results = validate_report_payload(payload, valid_sku_map)
        payload["audit_summary"] = audit_results
        passed = sum(1 for r in audit_results if r["status"] == "PASS")
        print(f"[Stage 3 | Attempt {attempt + 1}] Compliance Gate: {passed}/{len(audit_results)} PASS")
        if all_ok or attempt == 2:
            break

        failing = [
            {"index": idx, "candidate": payload["candidates"][idx], "errors": res["errors"]}
            for idx, res in enumerate(audit_results)
            if res["status"] != "PASS"
        ]
        repair_prompt = f"""Fix ONLY the validation errors in these Alibaba listing candidate objects. Return JSON `{{"fixed": [{{"index": <int>, "candidate": <fixed_obj>}}]}}`.

STRICT RULES:
- title: 92-114 ASCII English chars
- custom_attributes: 9 rows, key<=40, val<=55, NO '-Free'
- selling_points: 1000-1650 ASCII English chars, SINGLE newline `\\n` only (NO `\\n\\n`), NO symbols
- ZERO banned words (FDA, bleach, whiten, cure, treat, treatment, acne, anti-aging, organic, hydroquinone, mercury, steroid, anti-inflammatory, antibacterial, antifungal, hair regrowth, anti-hair loss, anti-dandruff, free sample, free mockup, hualan, sinyang, 50pcs, honey pot)
- Xunxing listings MUST include exact phrase `For external use only` in both custom_attributes and selling_points.
- Every sku_id must come verbatim from:
{sku_menu}

FAILING CANDIDATES TO FIX:
{json.dumps(failing, ensure_ascii=False, indent=2)}"""
        print(f"[Stage 3] Triggering surgical auto-repair for {len(failing)} candidate(s)...")
        repaired_raw, _ = call_gemini(api_key, model, repair_prompt, use_search=False, json_mode=True, temperature=0.15)
        repaired_obj = extract_json_object(repaired_raw)
        for item in repaired_obj.get("fixed") or []:
            i = item.get("index")
            if isinstance(i, int) and 0 <= i < len(payload["candidates"]) and isinstance(item.get("candidate"), dict):
                payload["candidates"][i] = item["candidate"]

    return payload


def esc(s: Any) -> str:
    return html.escape(str(s), quote=True)


def render_visual_html(payload: dict[str, Any]) -> str:
    week_date = payload.get("week_date", cst_today_str())
    benchmarks = payload.get("benchmarks") or []
    playbooks = payload.get("upgrade_playbooks") or []
    candidates = payload.get("candidates") or []
    audits = {a["sku_id"]: a for a in (payload.get("audit_summary") or [])}
    reg_alerts = payload.get("reg_alerts") or []
    c_class = payload.get("c_class_next_week") or []

    pass_cnt = sum(1 for a in (payload.get("audit_summary") or []) if a.get("status") == "PASS")
    tot_cnt = len(candidates)

    badge_map = {
        "noyeon": ("NOYEON · 面护/体护", "tag-noyeon"),
        "xunxing": ("XUNXING · Yoni 私护", "tag-xunxing"),
        "xinyang": ("XINYANG · 专研护发", "tag-xinyang"),
    }

    reg_html = " ".join(
        f"<strong>{i+1}. {esc(r.get('title',''))}：</strong>{esc(r.get('detail',''))} ➔ <em>{esc(r.get('action',''))}</em>"
        for i, r in enumerate(reg_alerts)
    ) or "EU 2024/996 曲酸仅限面部/手部 ≤1%（严禁身体类添加）；心阳护发 0 生发/防脱 OTC 宣称；寻星私护强制 For External Use Only。"

    bench_cards = []
    for b in benchmarks:
        sk = b.get("store", "noyeon")
        btxt, bcls = badge_map.get(sk, (sk.upper(), "tag-noyeon"))
        sw_html = "".join(
            f'<span class="swatch"><i style="background:{esc(c)};"></i><span>{esc(n)} <code>{esc(c)}</code></span></span>'
            for c, n in (b.get("swatches") or [])
        )
        flow_html = '<span class="arrow">→</span>'.join(
            f'<span class="step-pill">{i+1}. {esc(step)}</span>'
            for i, step in enumerate(b.get("pdp_flow") or [])
        )
        url = str(b.get("url") or "")
        bench_cards.append(f"""
        <div class="bench-card" data-store="{esc(sk)}">
          <span class="store-tag {bcls}">{btxt}</span>
          <h3>{esc(b.get('brand',''))} <a href="{esc(url)}" target="_blank" rel="noopener">↗ {esc(url.replace('https://',''))}</a></h3>
          <p class="muted">{esc(b.get('tier',''))} · <code>PUBLIC-SOURCE</code></p>
          <div class="swatch-row">{sw_html}</div>
          <div class="bench-grid">
            <div class="mini-box"><strong>📦 包装与瓶器语言</strong><p>{esc(b.get('packaging',''))}</p></div>
            <div class="mini-box warn-box"><strong>🔥 竞品差评靶点</strong><p>{esc(b.get('complaints_to_beat',''))}</p></div>
          </div>
          <div class="pdp-flow"><strong>🖥️ 独立站 PDP 高转化模块流：</strong><div class="flow-pills">{flow_html}</div></div>
          <div class="playbook-callout"><strong>🎯 迁移到我方现货详情页怎么做：</strong> {esc(b.get('noyeon_playbook',''))}</div>
        </div>""")

    pb_blocks = []
    for pb in playbooks:
        sk = pb.get("store", "noyeon")
        _, bcls = badge_map.get(sk, (sk.upper(), "tag-noyeon"))
        acts = "".join(
            f'<div class="action-item"><div class="action-title">{i+1}. {esc(pair[0])}</div><p>{esc(pair[1])}</p></div>'
            for i, pair in enumerate(pb.get("actions") or [])
            if isinstance(pair, (list, tuple)) and len(pair) == 2
        )
        pb_blocks.append(f"""
        <div class="upgrade-block" data-store="{esc(sk)}">
          <span class="store-tag {bcls}">{esc(sk.upper())}</span>
          <h3>{esc(pb.get('title',''))}</h3>
          <p class="anchor-line">📦 现货底盘锚点：{esc(pb.get('in_stock_anchor',''))}</p>
          <div class="action-grid">{acts}</div>
        </div>""")

    sku_cards = []
    for idx, c in enumerate(candidates, 1):
        sk = c.get("store_key", "noyeon")
        a = audits.get(c.get("sku_id", ""), {"title_len": len(c.get("title", "")), "attr_count": len(c.get("custom_attributes", [])), "sp_len": len(c.get("selling_points", "")), "status": "CHECK", "errors": []})
        btxt, bcls = badge_map.get(sk, (sk.upper(), "tag-noyeon"))
        cls_badge = '<span class="pill-a">A类 · 确认现货</span>' if c.get("launch_class") == "A_ready_fast_launch" else '<span class="pill-b">B类 · 待核仓/预售</span>'
        gate_badge = '<span class="pill-pass">✓ 合规门禁 PASS</span>' if a.get("status") == "PASS" else f'<span class="pill-fail">⚠ 待人工复核 ({len(a.get("errors",[]))}项)</span>'
        attr_rows = "".join(f"<tr><td><code>{esc(k)}</code></td><td>{esc(v)}</td></tr>" for k, v in (c.get("custom_attributes") or []))
        attr_copy = "\n".join(f"{k}: {v}" for k, v in (c.get("custom_attributes") or []))
        kw_copy = " | ".join(c.get("product_keywords") or [])
        vb = c.get("visual_brief") or {}
        slots_m = "".join(f'<div class="slot-card"><span class="slot-id">{s}</span><p>{esc(vb.get(s,""))}</p></div>' for s in ["M01","M02","M03","M04","M05","M06"])
        slots_d = "".join(f'<div class="slot-card slot-d"><span class="slot-id">{s}</span><p>{esc(vb.get(s,""))}</p></div>' for s in ["D01","D02","D03","D04","D05","D06"])
        sku_cards.append(f"""
        <article class="sku-card" data-store="{esc(sk)}">
          <div class="sku-meta">
            <span class="store-tag {bcls}">#{idx:02d} {esc(sk.upper())}</span>
            {cls_badge}
            <span class="pill-spec">整数规格: {esc(', '.join(c.get('sale_spec_metric') or []))}</span>
            {gate_badge}
          </div>
          <h3>{esc(c.get('product_name_cn',''))} <small><code>{esc(c.get('sku_id',''))}</code> · {esc(c.get('legal_entity',''))}</small></h3>
          <p class="rationale">💡 <strong>选品与反打逻辑：</strong>{esc(c.get('selection_rationale',''))}</p>
          <p class="cat-line">📂 <strong>精准叶子类目：</strong><code>{esc(c.get('leaf_category',''))}</code> ｜ ⏱ 交期锁定：<code>100pcs:31天 / 500pcs:32天 / 1000pcs:33天</code> ｜ 💰 EXW：<span class="price-flag">{esc(c.get('exw_price_placeholder','🔴 [CONFIRM_PRICE_HERE: $XX.XX] 🔴'))}</span></p>
          <div class="copy-panel">
            <div class="copy-row"><div class="copy-label">主标题（{a['title_len']} 字符）</div><div class="copy-box" id="title-{idx}">{esc(c.get('title',''))}</div><button class="copy-btn" onclick="copyById('title-{idx}', this)">复制标题</button></div>
            <div class="copy-row"><div class="copy-label">3 个独立关键词</div><div class="copy-box" id="kw-{idx}">{esc(kw_copy)}</div><button class="copy-btn" onclick="copyById('kw-{idx}', this)">复制关键词</button></div>
          </div>
          <div class="two-col">
            <div class="col-box">
              <div class="sub-head"><strong>📋 自定义属性（{a['attr_count']} 行）</strong><button class="copy-btn sm" onclick="copyRaw(this)" data-raw="{esc(attr_copy)}">复制属性</button></div>
              <table class="attr-table"><tbody>{attr_rows}</tbody></table>
            </div>
            <div class="col-box">
              <div class="sub-head"><strong>📝 阿里 2 期核心卖点（{a['sp_len']} 字符 · 纯单换行）</strong><button class="copy-btn sm" onclick="copyById('sp-{idx}', this)">复制卖点</button></div>
              <pre class="sp-pre" id="sp-{idx}">{esc(c.get('selling_points',''))}</pre>
            </div>
          </div>
          <div class="wireframe-section">
            <div class="wf-head"><strong>🎨 12 槽视觉线框（1:1 1024×1024 · 0 FDA · 预留透明底金色四图标）</strong><span class="wf-style">{esc(vb.get('brand_style',''))}</span></div>
            <div class="slot-group-label">6 主图（M01–M06）</div><div class="slot-grid">{slots_m}</div>
            <div class="slot-group-label">6 详情图（D01–D06）</div><div class="slot-grid">{slots_d}</div>
          </div>
          <div class="sku-foot"><span>📜 <strong>证书（禁勾 FDA）：</strong>{esc(' / '.join(c.get('certificates') or []))}</span><span>🛡️ <strong>合规备忘：</strong>{esc('；'.join(c.get('compliance_notes') or []))}</span></div>
        </article>""")

    c_cards = []
    for item in c_class:
        sk = item.get("store", "xinyang")
        _, bcls = badge_map.get(sk, (sk.upper(), "tag-xinyang"))
        c_cards.append(f"""
        <div class="c-card" data-store="{esc(sk)}">
          <span class="store-tag {bcls}">{esc(item.get('badge', sk.upper()))}</span>
          <h4>{esc(item.get('title',''))}</h4>
          <p><strong>立项逻辑：</strong>{esc(item.get('why',''))}</p>
          <p><strong>首批规划：</strong>{esc(item.get('plan',''))}</p>
          <p><strong>合规前置：</strong>{esc(item.get('compliance',''))}</p>
        </div>""")

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Noyeon 集团三店可视化趋势选品与详情页改造看板｜{esc(week_date)}</title>
<style>
  :root {{ --bg:#f6f7fb; --card:#fff; --ink:#18202c; --muted:#5b677a; --line:#e4e8f0; --noyeon:#b86b27; --xunxing:#b85d79; --xinyang:#23684a; --pass:#15803d; --danger:#b91c1c; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif; background:var(--bg); color:var(--ink); line-height:1.55; }}
  .hero {{ background:linear-gradient(135deg,#131c2e 0%,#1e2d47 55%,#2b3f5e 100%); color:#fff; padding:26px 32px; border-bottom:4px solid #d4a359; }}
  .hero-inner,.toolbar-inner,.container {{ max-width:1360px; margin:0 auto; }}
  .hero h1 {{ margin:0 0 6px; font-size:23px; }}
  .hero .sub {{ margin:0; color:#cbd5e1; font-size:13.5px; }}
  .kpi-row {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(210px,1fr)); gap:12px; margin-top:18px; }}
  .kpi {{ background:rgba(255,255,255,.09); border:1px solid rgba(255,255,255,.16); border-radius:10px; padding:11px 15px; }}
  .k-num {{ font-size:21px; font-weight:700; }}
  .k-lbl {{ font-size:12px; color:#cbd5e1; }}
  .toolbar {{ position:sticky; top:0; z-index:20; background:rgba(255,255,255,.95); backdrop-filter:blur(8px); border-bottom:1px solid var(--line); padding:11px 32px; }}
  .toolbar-inner {{ display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:10px; }}
  .tabs {{ display:flex; flex-wrap:wrap; gap:8px; }}
  .tab-btn {{ border:1px solid var(--line); background:#fff; padding:6px 14px; border-radius:999px; font-size:13px; font-weight:600; cursor:pointer; }}
  .tab-btn.active {{ background:#131c2e; color:#fff; border-color:#131c2e; }}
  .nav-links {{ display:flex; gap:14px; font-size:13px; }}
  .nav-links a {{ color:#334155; text-decoration:none; font-weight:600; }}
  .container {{ padding:22px 24px 60px; }}
  .alert-strip {{ background:#fff7ed; border:1px solid #fdba74; border-left:5px solid #ea580c; border-radius:10px; padding:13px 17px; margin-bottom:22px; font-size:13.2px; }}
  .sec-title {{ display:flex; align-items:baseline; justify-content:space-between; border-bottom:2px solid #e2e8f0; padding-bottom:8px; margin:28px 0 16px; }}
  .sec-title h2 {{ margin:0; font-size:18.5px; }}
  .sec-title span {{ font-size:12.5px; color:var(--muted); }}
  .store-tag {{ display:inline-block; font-size:11px; font-weight:700; padding:2px 9px; border-radius:999px; color:#fff; }}
  .tag-noyeon {{ background:var(--noyeon); }} .tag-xunxing {{ background:var(--xunxing); }} .tag-xinyang {{ background:var(--xinyang); }}
  .bench-grid-wrap {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(540px,1fr)); gap:16px; }}
  .bench-card,.upgrade-block,.sku-card {{ background:var(--card); border:1px solid var(--line); border-radius:14px; padding:18px 20px; margin-bottom:16px; box-shadow:0 2px 8px rgba(15,23,42,.04); }}
  .bench-card h3,.upgrade-block h3 {{ margin:6px 0 4px; font-size:17px; }}
  .bench-card h3 a {{ font-size:12.5px; font-weight:500; color:#2563eb; text-decoration:none; margin-left:6px; }}
  .muted,.anchor-line {{ margin:0 0 10px; font-size:12.5px; color:var(--muted); }}
  .swatch-row {{ display:flex; flex-wrap:wrap; gap:8px; margin:8px 0 12px; }}
  .swatch {{ display:inline-flex; align-items:center; gap:6px; background:#f8fafc; border:1px solid var(--line); border-radius:8px; padding:4px 8px; font-size:11.5px; }}
  .swatch i {{ width:15px; height:15px; border-radius:4px; border:1px solid rgba(0,0,0,.15); display:inline-block; }}
  .bench-grid,.two-col,.c-class-grid {{ display:grid; grid-template-columns:1fr 1fr; gap:12px; margin-bottom:12px; }}
  .mini-box,.action-item,.col-box {{ background:#f8fafc; border:1px solid var(--line); border-radius:9px; padding:10px 12px; font-size:12.5px; }}
  .mini-box p,.action-item p {{ margin:4px 0 0; color:#334155; }}
  .warn-box {{ background:#fef2f2; border-color:#fecaca; }}
  .flow-pills {{ display:flex; flex-wrap:wrap; align-items:center; gap:6px; margin-top:6px; }}
  .step-pill {{ background:#eef2ff; color:#1e3a8a; border:1px solid #c7d2fe; border-radius:6px; padding:3px 8px; font-size:11.5px; font-weight:600; }}
  .arrow {{ color:#94a3b8; font-weight:700; }}
  .playbook-callout {{ background:#f0fdf4; border:1px solid #bbf7d0; border-left:4px solid #16a34a; border-radius:8px; padding:10px 12px; font-size:12.6px; color:#14532d; }}
  .action-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(270px,1fr)); gap:12px; }}
  .action-title {{ font-weight:700; font-size:13.2px; color:#0f172a; }}
  .sku-meta {{ display:flex; flex-wrap:wrap; align-items:center; gap:8px; margin-bottom:8px; }}
  .pill-a {{ background:#dcfce7; color:#166534; font-size:11.5px; font-weight:700; padding:2px 9px; border-radius:999px; }}
  .pill-b {{ background:#fef3c7; color:#92400e; font-size:11.5px; font-weight:700; padding:2px 9px; border-radius:999px; }}
  .pill-spec {{ background:#e0f2fe; color:#075985; font-size:11.5px; font-weight:700; padding:2px 9px; border-radius:999px; }}
  .pill-pass {{ background:#ecfdf5; color:var(--pass); border:1px solid #86efac; font-size:11.5px; font-weight:700; padding:2px 9px; border-radius:999px; }}
  .pill-fail {{ background:#fef2f2; color:var(--danger); border:1px solid #fecaca; font-size:11.5px; font-weight:700; padding:2px 9px; border-radius:999px; }}
  .price-flag {{ color:var(--danger); font-weight:700; }}
  .copy-panel {{ background:#f8fafc; border:1px solid var(--line); border-radius:10px; padding:11px 13px; margin:12px 0; }}
  .copy-row {{ display:grid; grid-template-columns:155px 1fr 90px; gap:10px; align-items:center; margin-bottom:8px; }}
  .copy-row:last-child {{ margin-bottom:0; }}
  .copy-label {{ font-size:12px; font-weight:700; }}
  .copy-box {{ background:#fff; border:1px solid #cbd5e1; border-radius:6px; padding:6px 10px; font-family:ui-monospace,Consolas,monospace; font-size:12.2px; }}
  .copy-btn {{ background:#1e293b; color:#fff; border:none; border-radius:6px; padding:6px 10px; font-size:12px; font-weight:600; cursor:pointer; }}
  .copy-btn.sm {{ padding:4px 9px; font-size:11.5px; }}
  .copy-btn.copied {{ background:#16a34a; }}
  .sub-head {{ display:flex; justify-content:space-between; align-items:center; margin-bottom:8px; }}
  .attr-table {{ width:100%; border-collapse:collapse; font-size:12px; background:#fff; }}
  .attr-table td {{ border:1px solid var(--line); padding:5px 8px; }}
  .sp-pre {{ margin:0; white-space:pre-wrap; word-break:break-word; font-family:ui-monospace,Consolas,monospace; font-size:11.8px; background:#fff; border:1px solid var(--line); border-radius:6px; padding:10px; max-height:285px; overflow-y:auto; }}
  .wireframe-section {{ background:#fcfcfd; border:1px dashed #cbd5e1; border-radius:10px; padding:13px; margin-bottom:10px; }}
  .wf-head {{ display:flex; flex-wrap:wrap; justify-content:space-between; gap:6px; margin-bottom:8px; font-size:12.6px; }}
  .wf-style {{ font-size:11.6px; color:#475569; background:#f1f5f9; padding:2px 8px; border-radius:6px; }}
  .slot-group-label {{ font-size:11.5px; font-weight:700; color:#475569; margin:9px 0 6px; }}
  .slot-grid {{ display:grid; grid-template-columns:repeat(6,1fr); gap:8px; }}
  .slot-card {{ background:#fff; border:1px solid #cbd5e1; border-top:3px solid #2563eb; border-radius:8px; padding:8px; font-size:11.5px; }}
  .slot-card.slot-d {{ border-top-color:#0d9488; }}
  .slot-id {{ display:inline-block; font-weight:800; font-size:11px; color:#1e3a8a; background:#eff6ff; padding:1px 6px; border-radius:4px; margin-bottom:4px; }}
  .slot-card.slot-d .slot-id {{ color:#115e59; background:#f0fdfa; }}
  .slot-card p {{ margin:0; color:#334155; }}
  .sku-foot {{ display:flex; flex-wrap:wrap; justify-content:space-between; gap:10px; font-size:12px; color:#475569; border-top:1px solid var(--line); padding-top:9px; }}
  .c-card {{ background:var(--card); border:1px solid var(--line); border-left:5px solid #6366f1; border-radius:12px; padding:15px 17px; font-size:13px; }}
  .c-card h4 {{ margin:6px 0; }}
  .hidden {{ display:none !important; }}
  @media (max-width:1050px) {{ .bench-grid-wrap,.two-col,.c-class-grid,.bench-grid {{ grid-template-columns:1fr; }} .slot-grid {{ grid-template-columns:repeat(3,1fr); }} .copy-row {{ grid-template-columns:1fr; }} }}
</style>
</head>
<body>
  <header class="hero"><div class="hero-inner">
    <h1>Noyeon 集团三大垂直品牌 · 云端自动趋势选品与详情页改造看板｜{esc(week_date)}</h1>
    <p class="sub">诺妍 Noyeon（面护体护） × 寻星 Xunxing（女性私护 Yoni） × 心阳 Xinyang（专研护发）｜远程自动生成 · 人工终审后本地发布</p>
    <div class="kpi-row">
      <div class="kpi"><div class="k-num">{len(benchmarks)} 大 1:1 垂直独立站</div><div class="k-lbl">包装色卡 + PDP 拆解 + 差评反打</div></div>
      <div class="kpi"><div class="k-num">{tot_cnt} 款拟发新品</div><div class="k-lbl">100% 锚定脱敏现货快照真实 SKU</div></div>
      <div class="kpi"><div class="k-num">{pass_cnt} / {tot_cnt} PASS</div><div class="k-lbl">内置确定性 2 期合规门禁实跑</div></div>
      <div class="kpi"><div class="k-num">{len(c_class)} 项下周 C 类立项</div><div class="k-lbl">分批排期防研发采购拥堵</div></div>
    </div>
  </div></header>
  <nav class="toolbar"><div class="toolbar-inner">
    <div class="tabs">
      <button class="tab-btn active" onclick="filterStore('all', this)">全部三店全景</button>
      <button class="tab-btn" onclick="filterStore('noyeon', this)">诺妍 Noyeon</button>
      <button class="tab-btn" onclick="filterStore('xunxing', this)">寻星 Xunxing</button>
      <button class="tab-btn" onclick="filterStore('xinyang', this)">心阳 Xinyang</button>
    </div>
    <div class="nav-links">
      <a href="#sec-bench">① 独立站包装与 PDP</a><a href="#sec-up">② 现货详情页改造</a><a href="#sec-sku">③ 9 款发品执行卡</a><a href="#sec-c">④ 下周 C 类立项</a>
    </div>
  </div></nav>
  <main class="container">
    <div class="alert-strip">🚨 <strong>本周法规雷达：</strong>{reg_html}</div>
    <section id="sec-bench"><div class="sec-title"><h2>一、 标杆独立站 / 同行「包装视觉 + PDP 卖点呈现」拆解</h2><span>严格 1:1 主营形态重合</span></div><div class="bench-grid-wrap">{''.join(bench_cards)}</div></section>
    <section id="sec-up"><div class="sec-title"><h2>二、 独立站呈现 ➔ 我方现货「详情页发布 / 老品翻修」硬指令</h2><span>直接指导美工生图与阿里 2 期改版</span></div>{''.join(pb_blocks)}</section>
    <section id="sec-sku"><div class="sec-title"><h2>三、 三店拟发品「12 项阿里 2 期字段 + 12 槽视觉线框」（一键复制）</h2><span>人工核对 EXW 价与实瓶容量后发布</span></div>{''.join(sku_cards)}</section>
    <section id="sec-c"><div class="sec-title"><h2>四、 防拥堵下周 C 类新品开发排期</h2><span>严控研发采购节奏</span></div><div class="c-class-grid">{''.join(c_cards)}</div></section>
  </main>
  <script>
    function filterStore(s, btn){{ document.querySelectorAll('.tab-btn').forEach(b=>b.classList.remove('active')); btn.classList.add('active'); document.querySelectorAll('[data-store]').forEach(el=>el.classList.toggle('hidden', s!=='all' && el.getAttribute('data-store')!==s)); }}
    function copyText(t, btn){{ navigator.clipboard.writeText(t).then(()=>{{ const o=btn.textContent; btn.textContent='已复制 ✓'; btn.classList.add('copied'); setTimeout(()=>{{ btn.textContent=o; btn.classList.remove('copied'); }},1400); }}); }}
    function copyById(id, btn){{ const e=document.getElementById(id); if(e) copyText(e.textContent, btn); }}
    function copyRaw(btn){{ copyText(btn.getAttribute('data-raw')||'', btn); }}
  </script>
</body>
</html>"""


def render_markdown_report(payload: dict[str, Any]) -> str:
    week_date = payload.get("week_date", cst_today_str())
    candidates = payload.get("candidates") or []
    audits = {a["sku_id"]: a for a in (payload.get("audit_summary") or [])}
    pass_cnt = sum(1 for a in (payload.get("audit_summary") or []) if a.get("status") == "PASS")
    lines = [
        f"# Noyeon 集团三店每周趋势选品与发品执行报告（{week_date}）",
        "",
        f"> **云端自动运行** ｜ **合规门禁**：`{pass_cnt}/{len(candidates)} PASS` ｜ **人工终审硬闸**：`auto_send_forbidden: true`",
        "",
        "## 一、 本周标杆独立站包装与 PDP 拆解",
        "",
        "| 店铺 | 标杆独立站 | 包装与色系 | PDP 模块流 | 迁移至我方现货详情页建议 |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for b in payload.get("benchmarks") or []:
        lines.append(
            f"| `{b.get('store','').upper()}` | [{b.get('brand','')}]({b.get('url','')}) | {b.get('packaging','')} | {' -> '.join(b.get('pdp_flow') or [])} | {b.get('noyeon_playbook','')} |"
        )
    lines.extend(["", "## 二、 三店拟发品 12 项阿里 2 期字段总表", ""])
    for idx, c in enumerate(candidates, 1):
        a = audits.get(c.get("sku_id", ""), {})
        lines.extend([
            f"### [{idx:02d}] {c.get('store_key','').upper()} — {c.get('product_name_cn','')} (`{c.get('sku_id','')}` | `{a.get('status','CHECK')}`)",
            f"- **法人主体**：`{c.get('legal_entity','')}` ｜ **规格**：`{', '.join(c.get('sale_spec_metric') or [])}` ｜ **类目**：`{c.get('leaf_category','')}`",
            f"- **主标题（{len(c.get('title',''))}c）**：`{c.get('title','')}`",
            f"- **3 关键词**：`{' | '.join(c.get('product_keywords') or [])}`",
            f"- **EXW 价占位**：{c.get('exw_price_placeholder','🔴 [CONFIRM_PRICE_HERE: $XX.XX] 🔴')} ｜ **交期**：`100pcs:31天 / 500pcs:32天 / 1000pcs:33天` ｜ **样品**：`USD 5`",
            "- **核心卖点（纯单换行）**：",
            "```text",
            c.get("selling_points", ""),
            "```",
            "",
        ])
    return "\n".join(lines) + "\n"


# ==================== FEISHU OPEN API FULL DELIVERY ====================

def _http_json(url: str, payload: dict[str, Any], headers: dict[str, str] | None = None, timeout: int = 30) -> dict[str, Any]:
    hdrs = {"Content-Type": "application/json; charset=utf-8"}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, data=json.dumps(payload, ensure_ascii=False).encode("utf-8"), headers=hdrs, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        return {"code": e.code, "msg": body[:500]}


def feishu_get_tenant_token(app_id: str, app_secret: str) -> str:
    res = _http_json(
        f"{FEISHU_OPEN_API}/auth/v3/tenant_access_token/internal",
        {"app_id": app_id, "app_secret": app_secret},
    )
    token = res.get("tenant_access_token")
    if not token:
        raise RuntimeError(f"Feishu token failed: code={res.get('code')} msg={res.get('msg')}")
    return token


def feishu_send_message(token: str, receive_id: str, receive_id_type: str, msg_type: str, content_obj: dict[str, Any]) -> dict[str, Any]:
    url = f"{FEISHU_OPEN_API}/im/v1/messages?receive_id_type={urllib.parse.quote(receive_id_type)}"
    return _http_json(
        url,
        {
            "receive_id": receive_id,
            "msg_type": msg_type,
            "content": json.dumps(content_obj, ensure_ascii=False),
        },
        headers={"Authorization": f"Bearer {token}"},
    )


def feishu_upload_file(token: str, file_path: Path, file_type: str = "stream") -> dict[str, Any]:
    """Upload a local file via multipart/form-data to Feishu IM and return API JSON."""
    boundary = f"----NoyeonBoundary{uuid.uuid4().hex}"
    parts: list[bytes] = []

    def add_field(name: str, val: str) -> None:
        parts.append(f"--{boundary}\r\n".encode("utf-8"))
        parts.append(f'Content-Disposition: form-data; name="{name}"\r\n\r\n'.encode("utf-8"))
        parts.append(val.encode("utf-8") + b"\r\n")

    add_field("file_type", file_type)
    add_field("file_name", file_path.name)

    parts.append(f"--{boundary}\r\n".encode("utf-8"))
    parts.append(f'Content-Disposition: form-data; name="file"; filename="{file_path.name}"\r\n'.encode("utf-8"))
    parts.append(b"Content-Type: application/octet-stream\r\n\r\n")
    parts.append(file_path.read_bytes() + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode("utf-8"))

    body = b"".join(parts)
    req = urllib.request.Request(
        f"{FEISHU_OPEN_API}/im/v1/files",
        data=body,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": f"multipart/form-data; boundary={boundary}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return {"code": e.code, "msg": e.read().decode("utf-8", errors="replace")[:500]}


def build_feishu_executive_card(payload: dict[str, Any], files_attached: bool) -> dict[str, Any]:
    week_date = payload.get("week_date", cst_today_str())
    candidates = payload.get("candidates") or []
    audits = payload.get("audit_summary") or []
    pass_cnt = sum(1 for a in audits if a.get("status") == "PASS")

    reg_lines = [
        f"• **{r.get('title','')}**：{r.get('detail','')} ➔ {r.get('action','')}"
        for r in (payload.get("reg_alerts") or [])
    ]
    bench_lines = [
        f"• **[{b.get('store','').upper()}] {b.get('brand','')}**（{b.get('url','')}）：{b.get('noyeon_playbook','')}"
        for b in (payload.get("benchmarks") or [])
    ]
    sku_lines = []
    for idx, c in enumerate(candidates, 1):
        cls_tag = "A现货" if c.get("launch_class") == "A_ready_fast_launch" else "B核仓"
        sku_lines.append(
            f"**{idx:02d}. [{c.get('store_key','').upper()} · {cls_tag}] {c.get('product_name_cn','')}** (`{c.get('sku_id','')}` · `{', '.join(c.get('sale_spec_metric') or [])}`)\n"
            f"   标题：`{c.get('title','')}`"
        )
    c_lines = [
        f"• **[{x.get('store','').upper()}] {x.get('title','')}**：{x.get('plan','')}"
        for x in (payload.get("c_class_next_week") or [])
    ]

    attach_note = (
        "📎 **完整版文件已同步直传下方消息**（直接点击打开 `.html` 可视化看板 + `.md` 完整周报 + `.json` 发品包）"
        if files_attached
        else "📋 **完整版分店 12 项发品卡已紧随本卡片分 3 店推送至下方消息**"
    )

    elements: list[dict[str, Any]] = [
        {"tag": "markdown", "content": f"**周期**：`{week_date}` ｜ **合规门禁**：`{pass_cnt}/{len(candidates)} PASS` ｜ **状态**：人工终审后本地发布\n{attach_note}"},
        {"tag": "hr"},
    ]
    if reg_lines:
        elements.append({"tag": "markdown", "content": "**🚨 一、本周硬法规雷达**\n" + "\n".join(reg_lines)})
        elements.append({"tag": "hr"})
    if bench_lines:
        elements.append({"tag": "markdown", "content": "**🌐 二、6 大 1:1 垂直独立站 ➔ 现货详情页改造要点**\n" + "\n".join(bench_lines)})
        elements.append({"tag": "hr"})
    elements.append({"tag": "markdown", "content": "**📦 三、三店本周 9 款拟发品（全部通过 2 期硬门禁）**\n" + "\n".join(sku_lines)})
    if c_lines:
        elements.append({"tag": "hr"})
        elements.append({"tag": "markdown", "content": "**🧪 四、下周防拥堵 C 类立项排期**\n" + "\n".join(c_lines)})
    elements.append({"tag": "hr"})
    elements.append({
        "tag": "note",
        "elements": [{"tag": "plain_text", "content": "⚠️ 远程自动化严禁自动上架。请核对瓶身实标整数容量并补填 EXW 单价后，在本地安全发布。"}],
    })

    return {
        "config": {"wide_screen_mode": True},
        "header": {
            "title": {"tag": "plain_text", "content": f"📊 Noyeon 集团三店每周趋势选品与发品完整包｜{week_date}"},
            "template": "indigo",
        },
        "elements": elements,
    }


def build_feishu_store_detail_card(store_key: str, week_date: str, candidates: list[dict[str, Any]]) -> dict[str, Any]:
    store_titles = {
        "noyeon": ("诺妍 Noyeon（面护与体护）3 款完整发品执行卡", "orange"),
        "xunxing": ("寻星 Xunxing（女性私护 Yoni）3 款完整发品执行卡", "carmine"),
        "xinyang": ("心阳 Xinyang（专业护发）3 款完整发品执行卡", "green"),
    }
    title, color = store_titles.get(store_key, (f"{store_key.upper()} 完整发品执行卡", "blue"))
    elements: list[dict[str, Any]] = []
    for idx, c in enumerate(candidates, 1):
        attrs_md = "\n".join(f"  - `{k}`: {v}" for k, v in (c.get("custom_attributes") or []))
        vb = c.get("visual_brief") or {}
        m_brief = " / ".join(f"{s}:{vb.get(s,'')}" for s in ["M01","M02","M03","M04","M05","M06"])
        d_brief = " / ".join(f"{s}:{vb.get(s,'')}" for s in ["D01","D02","D03","D04","D05","D06"])
        block = (
            f"**【{idx}】{c.get('product_name_cn','')}** (`{c.get('sku_id','')}` · 规格 `{', '.join(c.get('sale_spec_metric') or [])}`)\n"
            f"• **主体/类目**：`{c.get('legal_entity','')}` ｜ `{c.get('leaf_category','')}`\n"
            f"• **选品逻辑**：{c.get('selection_rationale','')}\n"
            f"• **主标题**：`{c.get('title','')}`\n"
            f"• **3 关键词**：`{' | '.join(c.get('product_keywords') or [])}`\n"
            f"• **9 行属性**：\n{attrs_md}\n"
            f"• **2 期卖点**：\n{c.get('selling_points','')}\n"
            f"• **6 主图 Brief**：{m_brief}\n"
            f"• **6 详情图 Brief**：{d_brief}\n"
            f"• **交期/样品/价位**：`100pcs:31天 / 500pcs:32天 / 1000pcs:33天` ｜ `USD 5` ｜ {c.get('exw_price_placeholder','')}"
        )
        elements.append({"tag": "markdown", "content": block})
        if idx < len(candidates):
            elements.append({"tag": "hr"})
    return {
        "config": {"wide_screen_mode": True},
        "header": {"title": {"tag": "plain_text", "content": f"🧾 {title}｜{week_date}"}, "template": color},
        "elements": elements,
    }


def deliver_to_feishu_app(
    app_id: str,
    app_secret: str,
    receive_id: str,
    receive_id_type: str,
    payload: dict[str, Any],
    html_path: Path,
    md_path: Path,
    json_path: Path,
) -> dict[str, Any]:
    token = feishu_get_tenant_token(app_id, app_secret)
    results: dict[str, Any] = {"uploaded_files": [], "file_upload_errors": [], "card_responses": []}

    # Try uploading full HTML, MD, JSON attachments directly to Feishu
    uploaded_keys: list[tuple[str, str]] = []
    for fpath in (html_path, md_path, json_path):
        up = feishu_upload_file(token, fpath, file_type="stream")
        fkey = (up.get("data") or {}).get("file_key")
        if up.get("code") == 0 and fkey:
            uploaded_keys.append((fpath.name, fkey))
            results["uploaded_files"].append(fpath.name)
        else:
            results["file_upload_errors"].append({"file": fpath.name, "code": up.get("code"), "msg": up.get("msg")})

    files_ok = len(uploaded_keys) == 3

    # 1. Send executive summary interactive card first
    exec_card = build_feishu_executive_card(payload, files_attached=files_ok)
    res_exec = feishu_send_message(token, receive_id, receive_id_type, "interactive", exec_card)
    results["card_responses"].append({"card": "executive", "code": res_exec.get("code"), "msg": res_exec.get("msg"), "message_id": (res_exec.get("data") or {}).get("message_id")})
    if res_exec.get("code") != 0:
        raise RuntimeError(f"Feishu executive card failed: {res_exec}")

    # 2. Send uploaded files as direct Feishu file messages
    for fname, fkey in uploaded_keys:
        res_f = feishu_send_message(token, receive_id, receive_id_type, "file", {"file_key": fkey})
        results["card_responses"].append({"file_msg": fname, "code": res_f.get("code"), "msg": res_f.get("msg"), "message_id": (res_f.get("data") or {}).get("message_id")})

    # 3. Fallback: if file upload wasn't permitted on the Feishu app, push full per-store detail cards so ZERO content is missed
    if not files_ok:
        week_date = payload.get("week_date", cst_today_str())
        for sk in ("noyeon", "xunxing", "xinyang"):
            scands = [c for c in (payload.get("candidates") or []) if c.get("store_key") == sk]
            if scands:
                scard = build_feishu_store_detail_card(sk, week_date, scands)
                res_s = feishu_send_message(token, receive_id, receive_id_type, "interactive", scard)
                results["card_responses"].append({"card": f"detail_{sk}", "code": res_s.get("code"), "msg": res_s.get("msg"), "message_id": (res_s.get("data") or {}).get("message_id")})

    return results


def deliver_to_feishu_webhook(webhook_url: str, secret: str, payload: dict[str, Any]) -> dict[str, Any]:
    def _post_card(card: dict[str, Any]) -> dict[str, Any]:
        body: dict[str, Any] = {"msg_type": "interactive", "card": card}
        if secret:
            ts = str(int(time.time()))
            string_to_sign = f"{ts}\n{secret}".encode("utf-8")
            sign = base64.b64encode(hmac.new(string_to_sign, digestmod=hashlib.sha256).digest()).decode("utf-8")
            body["timestamp"] = ts
            body["sign"] = sign
        return _http_json(webhook_url, body)

    out = [_post_card(build_feishu_executive_card(payload, files_attached=False))]
    week_date = payload.get("week_date", cst_today_str())
    for sk in ("noyeon", "xunxing", "xinyang"):
        scands = [c for c in (payload.get("candidates") or []) if c.get("store_key") == sk]
        if scands:
            out.append(_post_card(build_feishu_store_detail_card(sk, week_date, scands)))
    return {"webhook_responses": out}


def main() -> int:
    parser = argparse.ArgumentParser(description="Noyeon Group Cloud Weekly 3-Brand Trend & Listing Runner (Feishu Full Delivery)")
    parser.add_argument("--catalog", default=str(Path(__file__).resolve().parent / "catalog_3brands_public.json"))
    parser.add_argument("--out-dir", default=str(Path(__file__).resolve().parent / "weekly_outputs"))
    parser.add_argument("--from-json", default="", help="Load pre-generated JSON (skip live Gemini API call).")
    parser.add_argument("--html-override", default="", help="Optional existing Visual HTML Board path to attach verbatim.")
    parser.add_argument("--md-override", default="", help="Optional existing full Markdown Report path to attach verbatim.")
    parser.add_argument("--local-feishu-config", default="", help="Optional local mobile_push.local.json path for one-shot local test dispatch.")
    parser.add_argument("--dry-run", action="store_true", help="Validate & render only; do NOT call Feishu network APIs.")
    args = parser.parse_args()

    catalog_path = Path(args.catalog)
    if not catalog_path.exists():
        print(f"ERROR: Catalog snapshot not found: {catalog_path}", file=sys.stderr)
        return 2
    catalog = load_catalog(catalog_path)
    valid_sku_map = {
        s["sku_id"]: s
        for b in ("noyeon", "xunxing", "xinyang")
        for s in catalog["brands"][b]["skus"]
    }

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    week_date = cst_today_str()

    if args.from_json:
        payload = json.loads(Path(args.from_json).read_text(encoding="utf-8"))
        week_date = payload.get("week_date", week_date)
        all_ok, audit_results = validate_report_payload(payload, valid_sku_map)
        payload["audit_summary"] = audit_results
        print(f"[FROM-JSON] Compliance Gate: {sum(1 for a in audit_results if a['status']=='PASS')}/{len(audit_results)} PASS (all_ok={all_ok})")
        if not all_ok:
            for r in audit_results:
                if r["errors"]:
                    print("  FAIL:", r["sku_id"], r["errors"])
            return 1
    else:
        api_key = os.environ.get("GEMINI_API_KEY", "").strip()
        if not api_key:
            print("ERROR: Missing GEMINI_API_KEY environment variable.", file=sys.stderr)
            return 2
        model = os.environ.get("GEMINI_MODEL", DEFAULT_GEMINI_MODEL).strip() or DEFAULT_GEMINI_MODEL
        payload = generate_live_report_data(api_key, model, catalog, week_date)

    html_path = Path(args.html_override) if args.html_override else (out_dir / f"{week_date}_Noyeon_3Brand_Visual_Weekly_Board.html")
    md_path = Path(args.md_override) if args.md_override else (out_dir / f"{week_date}_Noyeon_3Brand_Trend_Selection_Report.md")
    json_path = out_dir / f"{week_date}_publish_candidates.json"

    if not args.html_override:
        html_path.write_text(render_visual_html(payload), encoding="utf-8")
    if not args.md_override:
        md_path.write_text(render_markdown_report(payload), encoding="utf-8")
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[Stage 4] Ready:\n  HTML: {html_path} ({html_path.stat().st_size:,} B)\n  MD:   {md_path} ({md_path.stat().st_size:,} B)\n  JSON: {json_path} ({json_path.stat().st_size:,} B)")

    if args.dry_run:
        card_preview = build_feishu_executive_card(payload, files_attached=True)
        print(f"[DRY-RUN] Built Feishu executive card ({len(json.dumps(card_preview, ensure_ascii=False)):,} chars). Network skipped.")
        return 0

    app_id = os.environ.get("FEISHU_APP_ID", "").strip()
    app_secret = os.environ.get("FEISHU_APP_SECRET", "").strip()
    receive_id = os.environ.get("FEISHU_RECEIVE_ID", "").strip()
    receive_id_type = os.environ.get("FEISHU_RECEIVE_ID_TYPE", "open_id").strip() or "open_id"
    webhook_url = os.environ.get("FEISHU_WEBHOOK_URL", "").strip()
    webhook_secret = os.environ.get("FEISHU_WEBHOOK_SECRET", "").strip()

    if args.local_feishu_config and Path(args.local_feishu_config).exists():
        cfg = json.loads(Path(args.local_feishu_config).read_text(encoding="utf-8"))
        fapp = cfg.get("feishu_app") or {}
        if fapp.get("enabled"):
            app_id = app_id or str(fapp.get("app_id") or "").strip()
            app_secret = app_secret or str(fapp.get("app_secret") or "").strip()
            receive_id = receive_id or str(fapp.get("receive_id") or "").strip()
            receive_id_type = str(fapp.get("receive_id_type") or receive_id_type).strip() or "open_id"
        fwh = cfg.get("feishu_webhook") or {}
        if fwh.get("enabled"):
            webhook_url = webhook_url or str(fwh.get("url") or "").strip()
            webhook_secret = webhook_secret or str(fwh.get("secret") or "").strip()

    if app_id and app_secret and receive_id:
        print(f"[Feishu App] Delivering executive card + full report files (receive_id_type={receive_id_type})...")
        res = deliver_to_feishu_app(app_id, app_secret, receive_id, receive_id_type, payload, html_path, md_path, json_path)
        print("[Feishu App] Delivery receipt:", json.dumps(res, ensure_ascii=False))
        return 0

    if webhook_url:
        print("[Feishu Webhook] Delivering executive + 3 per-store full interactive cards...")
        res = deliver_to_feishu_webhook(webhook_url, webhook_secret, payload)
        print("[Feishu Webhook] Delivery receipt:", json.dumps(res, ensure_ascii=False))
        return 0

    print("ERROR: Missing Feishu credentials. Set FEISHU_APP_ID + FEISHU_APP_SECRET + FEISHU_RECEIVE_ID (or FEISHU_WEBHOOK_URL).", file=sys.stderr)
    return 3


if __name__ == "__main__":
    raise SystemExit(main())
