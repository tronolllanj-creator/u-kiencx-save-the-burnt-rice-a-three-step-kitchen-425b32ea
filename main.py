import os
import sys

STEPS = [
    "1. Kill heat, lid sealed, rest five minutes so steam releases the good grains.",
    "2. Gently fork-lift the clean rice into a bowl, stopping a finger-width above the black.",
    "3. Cover with a slice of onion for one minute, discard onion, fluff, add butter."
]

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = out_dir + os.sep + "entry.txt"

    content = "\n".join(STEPS) + "\n"

    if not (1 <= len(content) <= 280 and content.strip()):
        raise ValueError("content validation failed")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)

    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(out_path, len(content))

if __name__ == "__main__":
    main()
