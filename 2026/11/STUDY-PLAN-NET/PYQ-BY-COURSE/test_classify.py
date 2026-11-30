"""Inspect and classify Classical Mechanics Core questions."""
import json, re

HERE = "/home/ihjas/Documents/GitHub/SSC-FILES/2026/11/STUDY-PLAN-NET/PYQ-BY-COURSE"

with open(f"{HERE}/classical-mechanics-core.json", encoding="utf-8") as f:
    core = json.load(f)

print(f"Total: {len(core)}")
