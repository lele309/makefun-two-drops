import os

TEXT = "Two drops left, noted. The next pot is on whoever was supposed to brew it — this note is just here so you know we all know."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
