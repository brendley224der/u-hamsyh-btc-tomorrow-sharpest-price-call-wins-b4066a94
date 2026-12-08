#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins (make.fun).

Writes tomorrow's BTC call (for 9 December 2026) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: ./output/entry.txt).

The call was drafted, then revised once, and the sharper version kept:

  v1 (draft): "Tomorrow BTC reclaims $50,000 and pushes toward $52,000 as the
  Fed's fully priced-in 25bp hike clears the event risk hanging over the
  market and the relief rally off Saturday's $40,875 low extends; the call
  is dead if BTC falls back below $45,000."

  v2 (final, kept): one sentence, a committed direction and price path
  ($50,000 then $52,000), a single catalyst with its mechanism (the Fed's
  expected 25bp hike on 9 December is already fully priced in, so the
  decision removes the event risk behind the crash to $40,875), and an
  exact, checkable invalidation (any hourly close below $45,000).

  v2 wins over v1: it states the mechanism (priced-in, so the decision
  *removes* risk rather than merely "clearing" it), and its invalidation is
  a precise checkable condition (an hourly close) instead of a vague
  "falls back below".

Market facts behind the call (checked 8 December 2026, ~09:20 WIB):
  * BTC ~$47,500, rebounding from a $40,875 low on 5 December after
    crashing from ~$59,000 on 2 December.
  * The FOMC announces its rate decision on Wednesday 9 December at
    2:00 PM ET; futures price a 25bp hike to 4.00-4.25% at ~100%.

Pure standard library only; the output is a constant, so every run is
byte-identical.
"""

import os

CALL = (
    "Tomorrow BTC breaks back above $50,000 and runs to $52,000 because "
    "the Fed's expected 25bp hike is already fully priced in, so the "
    "decision removes the event risk behind the crash to $40,875 and lets "
    "the relief rally extend; the call is dead on any hourly close below "
    "$45,000."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()
