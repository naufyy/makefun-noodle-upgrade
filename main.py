"""One Instant Noodle Pack, One Genius Upgrade - entry program.

Writes the winning one-sentence noodle upgrade to /output/entry.txt.
"""
import os

TEXT = "Bloom the soup powder in a spoonful of smoking sesame oil before the water goes in, and the packet broth turns nutty, dark and almost restaurant-made."

# The gate allows 1 to 180 characters in one sentence; fail loudly if ever edited past it.
assert 1 <= len(TEXT) <= 180 and "\n" not in TEXT

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
