import os

# App Store description for LateAgain: benefit first, then scannable
# concrete features, then a download invitation.
LINES = [
    "LateAgain writes a believable, ready-to-send excuse for being "
    "late to work in seconds, so you stop typing sorry!! in the lift.",
    "\u2022 Pick the culprit: traffic, train, alarm, childcare, or a "
    "meeting that ran long",
    "\u2022 Choose your tone: sheepish, professional, or dryly funny",
    "\u2022 Tap once to copy, edit, or send with your ETA attached; "
    "save favorites for repeat mornings",
    "Download LateAgain and walk in late, not speechless.",
]

ENTRY = "\n".join(LINES)


def write_entry():
    """Write the listing copy to the grader's output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    write_entry()
