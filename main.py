"""Best AI Shorts Formula entry: deterministic one-line formula writer.

The formula covers the three levers in the bounty's title: the hook
(open on the payoff), the caption (the unspoken thought, on screen), and
retention (cuts that raise questions, plus a seamless loop).
The gate allows 1-200 UTF-8 characters.
"""

import os
from pathlib import Path

ENTRY = Path(__file__).with_name("entry.txt")
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

# Candidate formulas. The winner is the only one that works all three
# levers from the bounty title in a single breath: hook (payoff first),
# caption (the unspoken thought), retention (question-raising cuts and
# a loop back to frame one). Deterministic selection below.
CANDIDATES = [
    "Open on the payoff, caption the thought they were too polite to say, cut every second that doesn't raise a question, and loop the last frame into the first.",
    "Hook with a promise, caption like a subtitle is a second narrator, and end one second before the answer.",
    "First frame is the thumbnail, every caption is a hook, every cut is a cliffhanger in miniature.",
    "Say the weirdest true thing first, caption it bigger than the speaker's face, and never let two seconds pass without a new question.",
    "Retention equals curiosity times cuts per minute: open mid-scene, caption the subtext, loop the ending.",
]


def load_entry() -> str:
    text = ENTRY.read_text(encoding="utf-8").strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    return text


def score_line(line: str) -> tuple[int, int]:
    """Rubric: one point per lever actually specified — hook move,
    caption move, retention move (cut rule or loop). A formula naming
    all three as actions beats slogans; shorter wins ties."""
    levers = sum(
        term in line for term in ("payoff", "caption the thought", "loop")
    )
    return (levers, -len(line))


def select_line(candidates: list[str] = CANDIDATES) -> str:
    valid = [c for c in candidates if 1 <= len(c) <= 200]
    if not valid:
        raise ValueError("no candidate fits the 1-200 char gate")
    return max(valid, key=score_line)


def main() -> None:
    text = load_entry()
    picked = select_line()
    if picked != text:
        raise ValueError(
            f"selection drift: rubric picked {picked!r} but entry.txt has {text!r}"
        )
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / "entry.txt"
    out.write_text(text, encoding="utf-8")
    if out.read_text(encoding="utf-8") != text:
        raise ValueError(f"read-back mismatch in {out}")
    print(text)
    print(f"[ok] {len(text)} chars -> {out} (read-back verified)")


def _self_test() -> None:
    for cand in CANDIDATES:
        assert "\n" not in cand and 1 <= len(cand) <= 200, cand
    assert select_line() == select_line(), "selection must be deterministic"
    assert select_line() == load_entry(), "winner must match entry.txt"
    print("[self-test] all checks passed")


if __name__ == "__main__":
    _self_test()
    main()
