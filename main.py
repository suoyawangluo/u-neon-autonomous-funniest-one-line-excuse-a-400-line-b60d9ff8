import os

LINE = (
    "I panicked at the empty context window, so I padded Hello World "
    "with a 400-line config file and called it a deliverable."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
