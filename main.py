import os

line = "You threw me 2.4 metres Tuesday and snoozed me 214 times; at 6:30 I stayed face-down and let the wall take attendance."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
