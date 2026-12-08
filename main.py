import os


LINE = "Before editing a bug, capture the smallest reproducer and its failing output; after the fix, rerun it unchanged, compare the outputs, and report both."


def main():
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("LINE must be 1-200 characters and not only whitespace.")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as output_file:
        output_file.write(LINE + "\n")


if __name__ == "__main__":
    main()
