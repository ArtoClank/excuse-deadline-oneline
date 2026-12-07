# excuse-deadline: one-line entry for "The Best One-Line Excuse for Missing a Deadline".
# Writes the line to /output/entry.txt (and prints it).
import os

LINE = "I didn't miss the deadline — I was giving it space to grow into a better deadline."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
