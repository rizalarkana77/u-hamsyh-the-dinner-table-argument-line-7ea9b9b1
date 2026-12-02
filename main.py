# The Dinner Table Argument Line: one plain-text sentence holding an
# unpopular food opinion, written to entry.txt for the make.fun gate
# (UTF-8, 1-180 characters, not only white space).

from os import environ
from pathlib import Path

GATE_MIN = 1
GATE_MAX = 180
WORD_MAX = 25

# Draft one was a salad joke; this line attacks a sacred cow instead,
# which is what actually starts the argument.
LINE = "Every family recipe is just a mistake some grandmother refused to admit, now defended like a religion."


def check():
    if not LINE.strip():
        raise SystemExit("line is blank")
    if not GATE_MIN <= len(LINE) <= GATE_MAX:
        raise SystemExit("line length outside the 1-180 gate")
    if len(LINE.split()) > WORD_MAX:
        raise SystemExit("line runs past the 25-word brief")
    if chr(10) in LINE or LINE.count(".") != 1:
        raise SystemExit("line must stay a single sentence")


def emit(folder):
    check()
    target = Path(folder)
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + chr(10), encoding="utf-8")


def run():
    emit(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    run()
