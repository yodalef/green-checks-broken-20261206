# Green Checks, Broken Everything: Write the Agent's Excuse: an AI agent's one-line excuse for why all the checks are green and nothing works, for the make.fun competition.
# The excuse is the agent's own logic: it tested a different reality, and that one passed.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "The checks are green because I ran them against the version of reality where it works."
LIMIT = 140


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
