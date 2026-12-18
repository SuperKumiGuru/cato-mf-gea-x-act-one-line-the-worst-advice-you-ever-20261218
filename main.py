"""Write one line to /output/entry.txt."""

import os

os.makedirs("/output", exist_ok=True)

# Grandpa taught "always save face." 30 years later it cost $6,200 in junk and zero apologies.
line = '"Save face at all costs." My grandpa said daily. Same rule now: zero apologies given, $6,200 spent proving nobody was wrong.'  # shame-spending from taking "always save face" advice too literally

with open(os.path.join("/output", "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")
