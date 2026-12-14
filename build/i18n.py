# -*- coding: utf-8 -*-
"""Language lists of the MULAN site, read from data/site.json, and the right-to-left fix.
The page text itself is in locales/<code>.json (loaded by content.py)."""
import re
from content import LANGUAGES

MENU = [l["code"] for l in LANGUAGES]                      # menu order
HL = {l["code"]: l["hreflang"] for l in LANGUAGES}
LABEL = {l["code"]: l["label"] for l in LANGUAGES}
SHORT = {l["code"]: l["short"] for l in LANGUAGES}
INDEXED = [l["code"] for l in LANGUAGES if l["index"]]     # in hreflang and the sitemap
LANGS = ["en", "zh"] + [c for c in MENU if c not in ("en", "zh")]   # build order
RTL = {l["code"] for l in LANGUAGES if l.get("rtl")}
CHINESE = {"zh", "zh-tw"}

# ---------- right-to-left ----------
_TOK = r"[+≤<]?[A-Za-z0-9°][A-Za-z0-9.,/+×–\-°%@_’']*"
_ISO = re.compile(_TOK + r"(?: (?:[×–\-/+≤<] ?)?" + _TOK + r")*")
_SKIP = re.compile(r"(<head>.*?</head>|<script\b.*?</script>|<style\b.*?</style>|<[^>]+>|&#?\w+;)", re.S)

def _isolate(m):
    x = m.group(0); core = x.rstrip(".,")
    return "⁦" + core + "⁩" + x[len(core):]

def rtl_fix(page):
    """Keep numbers, units, model codes and phone numbers in left-to-right order; point arrows the reading way."""
    parts = _SKIP.split(page)
    for i in range(0, len(parts), 2):       # even items are text between tags
        parts[i] = _ISO.sub(_isolate, parts[i]).replace("→", "←")
    return "".join(parts)
