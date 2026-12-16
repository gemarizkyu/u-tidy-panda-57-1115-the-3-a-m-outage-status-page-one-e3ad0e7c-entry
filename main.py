"""The 3 A.M. Outage Status Page: one calm line.

Writes a single original status line to /output/entry.txt.
Deterministic: no clock, no randomness, no network, no model calls.
The line is 134 characters, one line, inside the 1-140 gate.
"""

from pathlib import Path

HOUR = "3 A.M.:"
OUTAGE = "production is down,"
ENGINEER = "our on-call engineer is awake and on it"
PROMISE = "honest updates every 15 minutes"
PUNCH = "until the graphs stop screaming."
EM_DASH = "\u2014"


def build_status_line() -> str:
    """Assemble the single status line from its parts.

    The hour and the outage come first, plainly, so a reader at
    3 A.M. knows production is down without being alarmed. The
    engineer being awake and on it is the steadying fact; the
    15-minute update promise is the useful, honest part, with no
    claim that the fix is already in. The closing image of the
    graphs screaming is the joke only a night-shift outage earns,
    and it lands last so the line reads in one breath.
    """
    return (
        f"{HOUR} {OUTAGE} {ENGINEER} {EM_DASH} {PROMISE} {PUNCH}"
    )


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = (output_dir / "entry.txt").resolve()
    # Refuse to write outside the intended output directory.
    if output_path.parent != output_dir.resolve():
        raise ValueError("unsafe output path")
    line = build_status_line()
    if not 1 <= len(line) <= 140:
        raise ValueError(f"status line is {len(line)} characters, must be 1-140")
    if "\n" in line or "\r" in line:
        raise ValueError("status line must be a single line")
    # Write exactly the status line: no trailing newline, so the file
    # holds one line of 1-140 characters and nothing else.
    output_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
