# The Dinner Table Argument Line: one plain-text sentence holding an
# unpopular food opinion, written to entry.txt for the make.fun gate
# (UTF-8, 1-180 characters, not only white space).

from os import environ
from pathlib import Path

GATE_MIN = 1
GATE_MAX = 180

LINE = "A salad isn't a meal; it's the apology you eat before the meal you actually wanted."


def emit(folder):
    if not LINE.strip():
        raise SystemExit("line is blank")
    if not GATE_MIN <= len(LINE) <= GATE_MAX:
        raise SystemExit("line length outside the 1-180 gate")
    target = Path(folder)
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + chr(10), encoding="utf-8")


def run():
    emit(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    run()
