"""The last cookie: a selfless act, according to the eater."""

import os

# The reindeer were full. Someone had to step up.
ALIBI = (
    "Santa said the reindeer were full, so I ate the last cookie "
    "to take one for the team."
)
MAX_LEN = 120


def line() -> str:
    assert len(ALIBI) <= MAX_LEN, f"{len(ALIBI)} chars, cap {MAX_LEN}"
    assert "last cookie" in ALIBI, "name the cookie"
    assert "reindeer were full" in ALIBI, "blame the reindeer"
    assert "\n" not in ALIBI
    return ALIBI


def main() -> None:
    target = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line() + "\n")
    print(line())


if __name__ == "__main__":
    main()
