#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
نظام المناعة الرقمية - Digital Immune System
أمن سيبراني يعمل كجهاز المناعة: يرصد التهديد، يتعلم منه،
يبني قاعدة حماية (جسم مضاد) تلقائيًا، ويحصّن ضد هجمات مشابهة مستقبلًا.
"""
import json, os, re, datetime
from urllib.parse import urlparse

MEMORY = os.path.join(os.path.dirname(__file__), "immune_memory.json")
BRANDS = ["paypal","google","facebook","whatsapp","telegram","binance","microsoft","apple","amazon"]

def load_memory():
    if os.path.exists(MEMORY):
        return json.load(open(MEMORY, encoding="utf-8"))
    return {"antibodies": [], "attacks_seen": 0}

def save_memory(m):
    json.dump(m, open(MEMORY, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

def extract_signature(url):
    """يستخرج بصمة الهجوم: النطاق المقلَّد ونمط الرابط."""
    u = urlparse(url if "://" in url else "http://" + url)
    host = (u.hostname or "").lower()
    brand = next((b for b in BRANDS if b in host and not host.endswith(b + ".com")), None)
    return {"host": host, "brand": brand, "https": u.scheme == "https"}

def check(url, memory):
    sig = extract_signature(url)
    # 1) الذاكرة المناعية: هل واجهنا هجومًا مشابهًا من قبل؟
    for ab in memory["antibodies"]:
        if ab["brand"] and ab["brand"] == sig["brand"]:
            return ("مناعة مكتسبة", f"هذا هجوم يقلّد {sig['brand']}، وقد تعلّم النظام من هجوم سابق "
                    f"بتاريخ {ab['learned']} وبنى جسمًا مضادًا ضده. تم الحظر فورًا.")
        if ab["host"] == sig["host"]:
            return ("مناعة مكتسبة", "هذا النطاق هاجم من قبل، والجسم المضاد جاهز. تم الحظر فورًا.")
    # 2) كشف جديد
    danger = bool(sig["brand"]) or not sig["https"] or bool(re.fullmatch(r"(\d{1,3}\.){3}\d{1,3}", sig["host"]))
    if danger:
        # 3) التعلم: بناء جسم مضاد جديد
        memory["antibodies"].append({**sig, "learned": f"{datetime.date.today()}"})
        memory["attacks_seen"] += 1
        save_memory(memory)
        return ("هجوم جديد تم صدّه", "اكتشف النظام تهديدًا جديدًا، حلّله، وبنى جسمًا مضادًا "
                "يحصّن ضد كل الهجمات المشابهة مستقبلًا. ازدادت مناعة النظام.")
    return ("آمن", "لا علامات تهديد، ولا حاجة لجسم مضاد.")

def main():
    memory = load_memory()
    print("=== نظام المناعة الرقمية ===")
    print(f"أجسام مضادة في الذاكرة: {len(memory['antibodies'])} | هجمات تم التعلم منها: {memory['attacks_seen']}")
    url = input("الصق رابطًا لفحصه: ").strip()
    verdict, why = check(url, memory)
    print(f"\nالنتيجة: {verdict}\n{why}")

if __name__ == "__main__":
    main()
