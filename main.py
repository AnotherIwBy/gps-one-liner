"""One-line GPS joke entry for the make.fun bounty
"The GPS Has No Idea Where You Are".

Writes the entry line to /output/entry.txt (1-200 chars, UTF-8).
"""

import os

LINE = "You have arrived at your destination: a goat. Please enjoy the goat, as I have no further instructions."

for path in ("/output/entry.txt", "output/entry.txt"):
    try:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass

print(LINE)
