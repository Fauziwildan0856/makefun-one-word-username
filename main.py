"""One Word, One Username, One Reward — entry program.

Entry: ``fitri-yang`` (10 characters).

Why this entry: it is the entrant's own make.fun username, sent as a
single word with no explanation, exactly as the bounty asks. It is one
word with no spaces, short and easy to remember, and it reads like a
handle its owner is proud to use — a personal name joined with a hyphen,
which keeps it a single token while staying readable at first glance.

The program writes the username with no trailing newline to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (falling back to ``/output`` when the
variable is not set), then reads the file back and verifies it is
UTF-8 text of 1 to 30 characters and not only whitespace, matching the
competition gate, before finishing.
"""

import os

USERNAME = "fitri-yang"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:
        raise SystemExit(
            f"cannot create output directory {output_dir!r}: {exc}"
        ) from exc
    entry_path = os.path.join(output_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(USERNAME)

    with open(entry_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()

    if written != USERNAME:
        raise SystemExit(
            "verification failed: entry.txt does not match the username"
        )
    if not 1 <= len(written) <= 30:
        raise SystemExit(
            "verification failed: entry must be 1-30 characters, "
            f"got {len(written)}"
        )
    if not written.strip():
        raise SystemExit("verification failed: entry must not be only whitespace")

    print(f"entry written and verified: {written!r} ({len(written)} characters)")


if __name__ == "__main__":
    main()
