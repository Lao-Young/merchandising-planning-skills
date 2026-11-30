#!/usr/bin/env python3
"""Bilingual garment taxonomy classifier with strict precedence rules (zero dependencies).

Prevents multi-keyword apparel names from leaking into wrong categories by enforcing:
1. Explicit cross-channel SPU override (keeps worklists, MAP pricing & stock transfers identical)
2. One-Piece / Bodysuit / Jumpsuit across BOTH name and master category FIRST
3. Short-Length Bottoms (shorts, biker, 3/4/5-inch inseam) BEFORE Long Pants
4. Bras, Tops/Outerwear, Dresses/Skirts, and Other fallback
"""

from __future__ import annotations

import argparse
from typing import Mapping

ONEPIECE_TOKENS = ("连体", "bodysuit", "onepiece", "one-piece", "jumpsuit", "romper", "unitard")
SHORTS_TOKENS = ("短裤", "骑行裤", "三分裤", "四分裤", "五分裤", "热裤", "biker", "short")
PANTS_TOKENS = ("长裤", "瑜伽裤", "阔腿裤", "打底裤", "运动裤", "卫裤", "legging", "pant", "trouser", "jogger")
BRA_TOKENS = ("文胸", "内衣", "bra", "bralette")
TOP_TOKENS = ("上衣", "背心", "外套", "夹克", "卫衣", "长袖", "短袖", "t恤", "tank", "top", "jacket", "hoodie", "tee", "shirt")
DRESS_TOKENS = ("连衣裙", "网球裙", "半身裙", "短裙", "dress", "skirt", "skort")


def classify_garment(
    spu: str,
    product_name: str = "",
    master_category: str = "",
    overrides: Mapping[str, str] | None = None,
) -> str:
    """Classify an apparel SPU using deterministic precedence rules."""
    if overrides and spu in overrides:
        return overrides[spu]

    combined = f"{product_name} {master_category}".lower()

    if any(tok in combined for tok in ONEPIECE_TOKENS):
        return "连体衣"
    if any(tok in combined for tok in SHORTS_TOKENS):
        return "短裤"
    if any(tok in combined for tok in PANTS_TOKENS):
        return "长裤"
    if any(tok in combined for tok in BRA_TOKENS):
        return "文胸"
    if any(tok in combined for tok in TOP_TOKENS):
        return "上衣与外套"
    if any(tok in combined for tok in DRESS_TOKENS):
        return "裙装"
    return "其他品类"


def main() -> int:
    parser = argparse.ArgumentParser(description="Garment taxonomy precedence classifier.")
    parser.add_argument("--demo", action="store_true", help="Run built-in precedence demonstration.")
    args = parser.parse_args()

    if args.demo:
        samples = [
            ("SPU-001", "Sculpt Ribbed Bodysuit Legging Set", "运动长裤", None),
            ("SPU-002", "高腰四分裤运动骑行打底", "运动裤/长裤", None),
            ("SPU-003", "Buttery Soft 28-inch Yoga Legging", "瑜伽裤", None),
            ("SPU-004", "Cross-Back Medium Support Sports Bra", "运动文胸", None),
            ("SPU-005", "Lightweight Warm-Up Zip Jacket", "外套", None),
            ("SPU-006", "Legacy Miscoded Track Bottom", "长裤", {"SPU-006": "短裤"}),
        ]
        print(f"{'SPU':<10} | {'Mapped Category':<10} | Input")
        print("-" * 74)
        for spu, name, cat, ov in samples:
            mapped = classify_garment(spu, name, cat, ov)
            tag = " [override]" if ov and spu in ov else ""
            print(f"{spu:<10} | {mapped:<10} | {name} ({cat}){tag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
