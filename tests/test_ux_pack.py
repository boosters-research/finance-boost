"""The five-part UX handoff pack is complete and each screen number is defined once."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PARTS = {n: (ROOT / f"Finance Boost {n}.txt").read_text(encoding="utf-8") for n in range(1, 6)}
OPEN_CLASHES = {"UX-47"}  # part 3 and part 5 both use it; awaiting a decision


def defined(text):
    ids = re.findall(r"^#+ \**(?:[\d.]+ )?(UX-C?\d+[A-Z]?(?: / UX-C?\d+[A-Z]?)*) [—-]", text, re.M)
    ids += re.findall(r"^\*\*Screen (UX-\d+)\b", text, re.M) + re.findall(r"^## \*\*[\d.]+ [^*]*screen (UX-\d+)\*\*", text, re.M)
    return [i for group in ids for i in group.split(" / ")]


def test_all_five_parts_exist_and_say_which_part_they_are():
    for n, text in PARTS.items():
        assert re.search(rf"(Result|Part) {n} of 5", text[:600]), n


def test_part_1_defines_the_global_screens():
    assert [f"UX-{n}" for n in range(16, 29)] == defined(PARTS[1])


def test_each_screen_number_is_defined_in_one_part_only():
    seen = {}
    for n, text in PARTS.items():
        for i in defined(text):
            if i in seen and i not in OPEN_CLASHES:
                raise AssertionError(f"{i} is defined in part {seen[i]} and part {n}")
            seen.setdefault(i, n)
    assert {f"UX-{n:02d}" for n in range(1, 15)} <= set(seen)
