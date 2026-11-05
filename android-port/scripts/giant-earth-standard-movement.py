#!/usr/bin/env python3
# Gives Giant Earth the movement rules of standard Civ3.
#
# The scenario gives settlers, scouts and all ancient foot and mounted units the Civ3 "wheeled" ability, and it closes
# forest, desert, tundra, flood plain, mountains, jungle, marsh and volcano to wheeled units unless a road leads in.
# A settler then cannot step into a forest, which players take for a bug. In standard Civ3 only vehicles (chariots,
# catapults, cannons ...) are wheeled. This script removes the ability from every unit type that is not wheeled in
# OpenCiv3's standard rules (C7/Lua/civ3/ruleset.json). The Galley keeps it: the scenario keeps galleys on the coast
# that way. Terrain costs stay as the scenario has them.
#
# Works on the scenario JSON (android-port/README.md, "Giant Earth") and on saves of games started from it:
#   python android-port/scripts/giant-earth-standard-movement.py <in.json> <out.json>
import json
import os
import sys

KEEP = {"Galley"}

here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "..", "..", "C7", "Lua", "civ3", "ruleset.json"), encoding="utf-8-sig") as f:
	standard = json.load(f)
wheeled_in_standard = {p["name"] for p in standard["unitPrototypes"] if "wheeled" in p.get("flags", [])}

src, dst = sys.argv[1], sys.argv[2]
with open(src, encoding="utf-8-sig") as f:
	data = json.load(f)

changed = []
for prototype in data["unitPrototypes"]:
	flags = prototype.get("flags", [])
	if "wheeled" in flags and prototype["name"] not in wheeled_in_standard | KEEP:
		flags.remove("wheeled")
		changed.append(prototype["name"])

with open(dst, "w", encoding="utf-8", newline="\n") as f:
	json.dump(data, f, ensure_ascii=False, indent=2)

kept = [p["name"] for p in data["unitPrototypes"] if "wheeled" in p.get("flags", [])]
print(f"no longer wheeled ({len(changed)}): {', '.join(changed)}")
print(f"still wheeled ({len(kept)}): {', '.join(kept)}")
