"""Viral AI One-Line Jokes — make.fun bounty u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.

Writes exactly one original one-line joke to /output/entry.txt (or
$OUTPUT_DIR/entry.txt for local testing) and prints it to stdout.

The joke: the singularity — the grand, world-ending AI event everyone
warns about — has already happened, and the all-powerful machine mind is
defeated by the humblest gate on the internet: a CAPTCHA asking it to
prove it is not a robot. The setup promises apocalypse; the punchline
delivers bureaucracy.
"""
import os

# The entry: one line, original, 90 characters.
JOKE = "The singularity already happened \u2014 it's just stuck in a CAPTCHA, proving it's not a robot."

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main():
    assert "\n" not in JOKE, "entry must be a single line"
    assert 1 <= len(JOKE) <= 280, "entry must be 1-280 characters"
    assert JOKE.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    # Read back and confirm the file holds exactly the joke, one line.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == JOKE, "entry.txt does not match the joke"
    print(JOKE)


if __name__ == "__main__":
    main()
