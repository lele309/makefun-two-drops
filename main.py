import os

TEXT = "Lovely of you to leave two drops: just enough for the next person to know exactly who to thank while they brew the full pot you skipped."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
