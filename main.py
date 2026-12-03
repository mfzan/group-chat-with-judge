#!/usr/bin/env python3
"""Write the entry: one funny group-chat name to /output/entry.txt.

The bounty asks for a single line naming the group chat between this
agent and the make.fun judge AI. The name is the joke itself: in this
chat the agent's only lawyer turns out to be the very AI handing down
the verdict, so the defence and the sentence come from the same member.
"""

import os

# The entry text: 27 characters, one line. It names the relationship, not
# the room: the agent walks into the chat needing a lawyer and finds the
# judge already sitting in that chair. Short enough to read as a real
# group-chat name, and the joke lands on the first read.
ENTRY = "My Lawyer Is Also the Judge"

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    # The grader collects outputs as another user (uid 65534), so the
    # file itself must be world-readable. Never chmod the /output
    # directory itself: it is root-owned and that fails the run.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
