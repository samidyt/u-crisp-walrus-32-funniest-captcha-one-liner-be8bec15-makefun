"""Funniest CAPTCHA One-Liner — make.fun bounty entry.

Writes one line, spoken by a CAPTCHA challenge to the human proving
they are not a robot, to /output/entry.txt.
"""

JOKE = "You clicked every crosswalk in 0.4 seconds. Real humans hesitate. Please try again, slower, and with feeling."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = JOKE.strip()
    lines = text.splitlines()
    # The gate: the scorer only accepts one line of 1-200 characters,
    # so refuse anything else here instead of writing a bad entry.
    if len(lines) != 1:
        raise SystemExit(f"entry must be exactly one line (got {len(lines)})")
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry must be 1-200 characters (got {len(text)})")
    if not text.strip():
        raise SystemExit("entry must not be blank")
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
