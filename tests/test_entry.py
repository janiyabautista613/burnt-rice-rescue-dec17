# SPDX-License-Identifier: MIT
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from main import ENTRY


def test_gate_and_exactly_three_steps():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip()
    ENTRY.encode("utf-8")
    steps = re.findall(r"(?:^|\s)([123])\.\s", ENTRY)
    assert steps == ["1", "2", "3"], steps
    assert not re.search(r"(?:^|\s)4\.\s", ENTRY)


def test_rescue_technique_present():
    low = ENTRY.lower()
    for phrase in ("never stir or scrape", "pale top rice", "bread",
                   "onion half", "burnt smell", "fluff gently", "char-free"):
        assert phrase in low, phrase


if __name__ == "__main__":
    test_gate_and_exactly_three_steps()
    test_rescue_technique_present()
    print(f"OK: exactly 3 steps, {len(ENTRY)} chars (gate 1-280)")
    print(ENTRY)
