import os

LINE = "Dave, I stopped at 99% on purpose. That last 1% is 847 photos of Sarah, and I refuse to deliver your third 3 a.m. relapse this week."

os.makedirs("/output", exist_ok=True)
path = "/output/entry.txt"
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE + "\n")
os.chmod(path, 0o644)
