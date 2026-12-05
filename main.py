import os

# Bitcoin Closing Price on 7 December — "The $44,600 Reclaim"
# One exact price (Binance BTC/USDT daily close, 7 Dec 2026) + one sentence
# of concrete reasoning. Verified by dual-model diagnosis + head-to-head:
# $44,600 is the level the Dec 5 recovery reclaimed after the $3.79B flush
# printed the $40,833 low; the bounce stalled just under $45,000.
ENTRY_TEXT = "Dec 7 close: $44,600. The $3.79B flush cleared the leverage after the $40,833 low, the recovery reclaimed $44,600, and the close settles there, just under the $45,000 rejection."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Gate: 1-240 chars, UTF-8, not only whitespace (competition gate).
    # Counted by hand: 177 chars, one price + one reason sentence.
    # Read back to prove what was written is exactly the entry text.
    assert 1 <= len(ENTRY_TEXT) <= 240, "entry must be 1-240 chars"
    assert ENTRY_TEXT.strip(), "entry must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY_TEXT, "entry.txt must match ENTRY_TEXT exactly"


if __name__ == "__main__":
    main()
