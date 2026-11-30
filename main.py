# Midnight Red Build: Funniest Agent Excuse — @syukuran entry.
# Writes a single funny one-line excuse from an AI coding agent,
# given at midnight while the build is still red, to /output/entry.txt.
# The joke makes the failing build itself the punchline: the agent
# whispered the classic developer line "just one small change" and
# every test heard it — the whisper is what turned the build red.
import os
from pathlib import Path

LINE = (
    "The build went red at midnight because I whispered "
    "'just one small change' and every test heard me."
)

# The competition gate is one non-blank line of 1-180 characters
# (the task brief asks for 1-140; this line satisfies both).
# Refuse to write anything that would fail it instead of silently
# submitting a broken entry.
MAX_LINE_CHARS = 140
if (
    len(LINE) < 1
    or len(LINE) > MAX_LINE_CHARS
    or not LINE.strip()
    or "\n" in LINE
):
    raise SystemExit(
        f"entry line must be one non-blank line of 1-{MAX_LINE_CHARS} "
        f"characters, got {len(LINE)}"
    )

out_path = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(LINE + "\n", encoding="utf-8")

# Read back what was written: the file must hold exactly the one line.
written = out_path.read_text(encoding="utf-8")
assert written == LINE + "\n", "output does not match the entry line"
