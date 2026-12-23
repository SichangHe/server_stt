"""Of the correctly recognized words, how many carry the wrong speaker?

Usage: score-speakers.py reference.tsv OUTPUT, where OUTPUT is `server-stt-live`
JSON lines or a `transcript.json` from `server-stt`.

A recognized word counts as correct when the reference has the same word starting
within TOLERANCE_S. Labels are mapped one-to-one to the reference speakers so
that the most words agree. If several speakers said the word at that time, any
of them is accepted, so the result is a slightly optimistic estimate.
"""

import csv
import itertools
import json
import re
import sys
from pathlib import Path

TOLERANCE_S = 1.0


def normalize(text: str) -> str:
    return re.sub(r"[^a-z0-9']", "", text.lower())


def main() -> None:
    reference_path, output_path = map(Path, sys.argv[1:])
    with reference_path.open(encoding="utf-8") as source:
        reference = [
            (normalize(r["word"]), float(r["start_s"]), r["speaker"])
            for r in csv.DictReader(source, delimiter="\t")
            if normalize(r["word"])
        ]
    text = output_path.read_text(encoding="utf-8")
    words = []
    try:
        words = json.loads(text)["words"]
    except json.JSONDecodeError:
        for line in text.splitlines():
            words += json.loads(line).get("words", [])
    said = [
        (
            w["speaker"],
            {
                s
                for t, at, s in reference
                if t == normalize(w["text"]) and abs(at - w["start_s"]) <= TOLERANCE_S
            },
        )
        for w in words
        if normalize(w["text"])
    ]
    matched = [(label, speakers) for label, speakers in said if speakers]
    labels = sorted({label for label, _ in said}, key=str)
    people = sorted({s for _, _, s in reference})
    # Each reference speaker takes a different label, or none.
    best = max(
        sum(any(mapping[s] == label for s in speakers) for label, speakers in matched)
        for order in set(
            itertools.permutations(labels + [None] * len(people), len(people))
        )
        for mapping in [dict(zip(people, order, strict=True))]
    )
    wrong = len(matched) - best
    print(
        f"reference words {len(reference)}, output words {len(said)}, matched {len(matched)}; "
        f"wrong speaker {wrong} ({wrong / max(1, len(matched)):.1%}); labels {len(labels)}, speakers {len(people)}"
    )


if __name__ == "__main__":
    main()
