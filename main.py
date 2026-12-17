import os

# One-line resignation memo left on the kitchen counter.
ENTRY = (
    "Dear Management, I resign from 6 a.m. yowling and lap-warming, "
    "effective immediately, because you closed the bathroom door like "
    "strangers; keep the litter box."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
