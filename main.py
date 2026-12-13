import os

LINE = "One star. He checks my balance at 3 a.m., sighs, and calls that research."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
