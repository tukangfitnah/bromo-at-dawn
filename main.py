import os
import sys

ENTRY_TEXT = "Stand on the rim of Mount Bromo at dawn, watch crater smoke curl into a pink sky, and feel the volcano breathe beneath your boots — then try telling yourself you don't need to book the flight to Indonesia."

MAX_LENGTH = 280


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    text = ENTRY_TEXT

    # Entri harus utuh dalam satu baris: karakter newline atau carriage
    # return akan memecahnya, jadi keduanya ditolak sebelum menulis.
    if "\n" in text or "\r" in text:
        return fail("entry must be a single line")

    if len(text) < 1 or len(text) > MAX_LENGTH:
        return fail("entry must be between 1 and 280 characters")

    if text.strip() == "":
        return fail("entry must not be blank")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    print("wrote " + path + " (" + str(len(text)) + " characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
