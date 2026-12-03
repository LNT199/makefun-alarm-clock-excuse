"""The Alarm Clock's Funniest Excuse — replacement entry.

The clock quits its job and joins a band: it keeps time now, but not for you.
"""

import os

ENTRY = "You set me for 6 a.m. I joined Dave's band. I keep time now, not for you."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
