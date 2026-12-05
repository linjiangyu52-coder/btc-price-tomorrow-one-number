"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single Bitcoin price call for tomorrow plus one sentence of
reasoning to /output/entry.txt. Standard library only, deterministic.

Market context at time of writing (2026-12-05 ~17:30 UTC): BTC ~$42,900,
down ~15% in 24h after a Friday flash crash to an intraday low near
$40,833 on a multi-billion-dollar liquidation flush; the prior close was
near $50,558. The call below is a relief-bounce close back toward the
pre-crash shelf, not a retest of the low.

Self-checks before writing (mirroring the competition gate):
  - UTF-8 text, 1-280 characters, not whitespace-only;
  - exactly ONE specific USD price (a range, a band, or several prices
    is not a call);
  - exactly one sentence of reasoning.
"""

import os
import re

FORECAST = (
    "Bitcoin closes tomorrow at $44,150, because after a "
    "multi-billion-dollar liquidation flush drove it to its intraday "
    "low, dip buyers defend that shelf and short-covering lifts the "
    "close back up."
)

OUTPUT_PATH = "/output/entry.txt"
PRICE_RE = re.compile(r"\$\d[\d,]*\d|\$\d")


def validate(text: str) -> str:
    """Return the single USD price, raising if the call is not exact."""
    text.encode("utf-8")  # must be UTF-8 text
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    prices = PRICE_RE.findall(text)
    if len(prices) != 1:
        raise ValueError(f"entry must name exactly one price, found {prices}")
    sentences = [s for s in text.split(".") if s.strip()]
    if len(sentences) != 1:
        raise ValueError("entry must be exactly one sentence")
    return prices[0]


def main() -> None:
    text = FORECAST.strip()
    price = validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH} (call: {price}):")
    print(text)


if __name__ == "__main__":
    main()
