# -*- coding: utf-8 -*-
"""Loads the page text from locales/<code>.json and the language-neutral facts from data/.

Every language file has the same keys as locales/en.json. A missing or unknown key stops the build, so a
page is never published half in English. English and Chinese company facts live in data/brand.json
(edit them there); the other languages translate them as brand.one_line and brand.markets."""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRAND_KEYS = {"brand.one_line": "one_line_", "brand.markets": "markets_"}
MAY_BE_EMPTY = {"ui.blog_note"}
SNAPSHOT = os.path.join(ROOT, "locales", "_translated_from.json")


def read_json(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return json.load(f)


SITE_DATA = read_json("data", "site.json")
BRAND = read_json("data", "brand.json")
LANGUAGES = SITE_DATA["languages"]


def load_tables():
    """{code: {key: text}} for every language in data/site.json, checked against English."""
    tables, errors = {}, []
    for lang in LANGUAGES:
        code = lang["code"]
        t = read_json("locales", code + ".json")
        if code in ("en", "zh"):
            t.update({k: BRAND[p + code] for k, p in BRAND_KEYS.items()})
        tables[code] = t
    en = tables["en"]
    fields = lambda s: sorted(re.findall(r"\{\w+\}", s))
    for code, t in tables.items():
        for k in en:
            if k not in t or (not t[k].strip() and k not in MAY_BE_EMPTY):
                errors.append(f"locales/{code}.json: missing {k}")
            elif fields(t[k]) != fields(en[k]):
                errors.append(f"locales/{code}.json: {k} must keep the placeholders {fields(en[k])}")
        errors += [f"locales/{code}.json: unknown key {k} (not in en.json)" for k in t if k not in en]
    if errors:
        sys.exit("\n".join(errors[:40] + ([f"... {len(errors) - 40} more"] if len(errors) > 40 else [])))
    return tables


def stale_keys(en):
    """English strings that changed (or were added) since the translations were last updated."""
    if not os.path.exists(SNAPSHOT):
        return []
    old = read_json("locales", "_translated_from.json")
    return [k for k in en if old.get(k) != en[k]]


def accept_translations(en):
    with open(SNAPSHOT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(en, f, ensure_ascii=False, indent=2)
        f.write("\n")


def numbered(t, prefix, *fields):
    """[(field values)] for prefix.1, prefix.2, ... (or plain strings when no fields are given)."""
    out, i = [], 1
    while True:
        keys = [f"{prefix}.{i}.{f}" for f in fields] if fields else [f"{prefix}.{i}"]
        if keys[0] not in t:
            return out
        out.append(tuple(t[k] for k in keys) if fields else t[keys[0]])
        i += 1


TABLES = load_tables()
CODES = [l["code"] for l in LANGUAGES]

UI, HOME_FAQ, ABOUT, WHY, BUYERS, FIGURES, SRC, ONE, MARKETS = ({} for _ in range(9))
PILLARS = {k: {} for k in SITE_DATA["pillars"]}
GROUPS = {k: {} for k in SITE_DATA["groups"]}
PRODUCTS = [dict(p) for p in SITE_DATA["products"]]

for lang in LANGUAGES:
    c = lang["code"]
    t = TABLES[c]
    UI[c] = {k[3:]: v for k, v in t.items() if k.startswith("ui.")}
    UI[c]["locale"] = lang["og_locale"]
    SRC[c] = t["home.source"]
    ONE[c] = t["brand.one_line"]
    MARKETS[c] = t["brand.markets"]
    HOME_FAQ[c] = numbered(t, "home.faq", "q", "a")
    ABOUT[c] = numbered(t, "about.p")
    FIGURES[c] = numbered(t, "home.figure", "value", "label")
    WHY[c] = [(q, a, s) for (q, a), s in zip(numbered(t, "home.why", "title", "text"), SITE_DATA["home_why_products"])]
    BUYERS[c] = {"h": t["home.buyers.title"], "markets": t["home.buyers.markets"], "market_list": numbered(t, "home.buyers.market"),
                 "items": [(a, d, s) for (a, d), s in zip(numbered(t, "home.buyers.item", "title", "text"), SITE_DATA["home_buyer_products"])]}
    for k, d in PILLARS.items():
        d[c] = t["pillar." + k]
    for k, d in GROUPS.items():
        d[c] = t["group." + k]
    for p in PRODUCTS:
        pre = f"product.{p['slug']}."
        p["name" if c == "en" else "name_" + c] = t[pre + "name"]
        p[c] = {k: t[pre + k] for k in ("title", "desc", "h1", "lead", "answer")}
        p[c]["who"] = numbered(t, pre + "who")
        p[c]["problems"] = numbered(t, pre + "problems")
        p[c]["features"] = numbered(t, pre + "features", "title", "text")
        p[c]["proof"] = numbered(t, pre + "proof", "label", "value")
        p[c]["faq"] = numbered(t, pre + "faq", "q", "a")
