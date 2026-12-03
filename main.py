import os

ENTRY = "You set me for 6 p.m. I rang at 6 p.m. sharp — you wanted a wake-up, I gave you a dinner bell."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
