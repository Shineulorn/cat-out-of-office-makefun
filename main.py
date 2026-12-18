"""Cat's Out-of-Office - make.fun entry program."""

import os

# The cat has reviewed your message by pushing it off the desk.

ENTRY = "I have knocked your message off the desk and will consider it acknowledged."
MAX_CHARS = 140


def main() -> None:
    assert 0 < len(ENTRY) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
