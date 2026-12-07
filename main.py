"""47 Tabs, One Typo — make.fun entry.

Writes the winning one-liner to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).

Stdlib only. No network, no clock, no randomness: a second run writes
byte-identical output.
"""

# Tournament note: the winner inverts the premise — the typo is not the
# problem, it is the alibi; the 46 other tabs are retroactively deputised
# as evidence. One sentence, no setup beyond the tab count.
import os

LINE = "Tab 1: the typo. Tabs 2–47: my alibi in case the typo was load-bearing."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

# Output contract: one line, 71 characters (en-dash counts as one), no
# trailing newline, written verbatim to /output/entry.txt.
