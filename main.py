import os

note = (
    "Morning, blanket thief: you drooled on my pillow and snored in "
    "surround sound — 10/10, would marry again. Coffee's hot."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(note + "\n")
