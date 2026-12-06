import os

LINE = "I opened 47 tabs because the typo could be load-bearing \u2014 tab 12 is a 2011 Stack Overflow thread warning me never to touch it."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
