ENTRY = "I put in a hundred drizzles with no pension, so when this sideways gust hit the lake-size puddle outside your quarterly meeting, I clocked out for good."

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main():
    assert len(ENTRY) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
