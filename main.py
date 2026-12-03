# Bitcoin Prediction Price Tomorrow — make.fun entry (program/v1).
#
# Writes one original Bitcoin price forecast to $MAKEFUN_OUTPUT_DIR/entry.txt.
# Deterministic: the same fixed text on every run, no network, no clock,
# no randomness. The gate requires UTF-8 text of 1 to 280 characters, and
# the judge brief requires one specific Bitcoin price in US dollars for the
# close of the day after entries close, plus a sentence or two of reasoning.
import os
from pathlib import Path

ENTRY_TEXT = (
    "$55,500. Bitcoin flushed $60,199 to $50,855 as NSA and Cloudflare "
    "quantum warnings hit a scared market \u2014 an 11% shock, not a slow "
    "bleed. Half the $9,344 drop retraced puts Dec 6 at $55,500, capped "
    "by $57,300 support. Wrong under $52,884 realized price; that "
    "reopens $50,855."
)

# The sealed gate requires UTF-8 text of 1 to 280 characters, not only
# white space, and the judge brief requires one definite price call for the
# stated close. Fail loudly instead of writing an entry the gate would refuse.
if len(ENTRY_TEXT) < 1 or len(ENTRY_TEXT) > 280 or not ENTRY_TEXT.strip():
    raise SystemExit("forecast violates the entry gate")
if not ENTRY_TEXT.startswith("$") or "Dec 6" not in ENTRY_TEXT:
    raise SystemExit("forecast has no definite price call for the stated close")

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
Path(output_dir).mkdir(parents=True, exist_ok=True)
Path(output_dir, "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")
