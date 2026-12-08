#!/usr/bin/env python3
"""Check that the brand kit agrees with itself.

Fails (exit 1) when tokens.css and tokens.json differ, when a mark file is not well formed SVG, when a drawing sets
the retired two-word name, or when IDENTITY.md and tokens.json disagree on the tagline or the one line description.
Run from anywhere: python3 scripts/check-kit.py
"""
import json
import pathlib
import re
import sys
import xml.dom.minidom

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []

tokens = json.loads((ROOT / "tokens.json").read_text(encoding="utf-8"))
css = (ROOT / "tokens.css").read_text(encoding="utf-8")


def block(selector_pattern):
    m = re.search(selector_pattern + r"\s*\{(.*?)\}", css, re.S)
    return dict(re.findall(r"--cd-([a-z0-9-]+):\s*([^;]+);", m.group(1))) if m else {}


light, dark = block(r":root"), block(r"\.dark,\s*\[data-theme=\"dark\"\]")

want_light = dict(tokens["color"]["light"])
want_light.update(tokens["font"])
want_light["wrap"] = tokens["layout"]["wrap"]
want_light.update({"radius-" + k: v for k, v in tokens["radius"].items()})
want_light["radius"] = "var(--cd-radius-lg)"
want_light["shadow"] = tokens["shadow"]["light"]
want_dark = dict(tokens["color"]["dark"])
want_dark["shadow"] = tokens["shadow"]["dark"]

for label, got, want in (("light", light, want_light), ("dark", dark, want_dark)):
    if got != want:
        for k in sorted(set(got) | set(want)):
            if got.get(k) != want.get(k):
                errors.append(f"tokens.css {label} --cd-{k}: css={got.get(k)!r} json={want.get(k)!r}")

if set(tokens["color"]["light"]) != set(tokens["color"]["dark"]):
    errors.append("the light and dark colour sets name different tokens")

for svg in sorted((ROOT / "mark").glob("*.svg")):
    text = svg.read_text(encoding="utf-8")
    try:
        xml.dom.minidom.parseString(text)
    except Exception as exc:  # noqa: BLE001
        errors.append(f"{svg.name}: not well formed SVG ({exc})")
    if re.search(r"custom\s+domain", text, re.I):
        errors.append(f"{svg.name}: sets the retired two-word name")

identity = (ROOT / "IDENTITY.md").read_text(encoding="utf-8")
for field in ("tagline", "description"):
    if tokens[field] not in identity:
        errors.append(f"IDENTITY.md does not carry the {field} from tokens.json")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("brand kit ok")
