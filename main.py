from pathlib import Path

LINE = "Two drops left, noted. The next pot is on whoever was supposed to brew it — this note is just here so you know we all know."

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE.strip(), encoding="utf-8")
