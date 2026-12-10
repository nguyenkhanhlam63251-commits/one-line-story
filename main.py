import os
import pathlib

line = "On her last night as lighthouse keeper, Mara lit the lamp one final time, watched the ships turn toward a shore she would never see again, and finally understood that letting go was the light itself."
pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(line, encoding="utf-8")
os.chmod("/output/entry.txt", 0o644)
