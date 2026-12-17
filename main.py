"""Wi-Fi router confession contest entry generator."""

import os

# The router has been choosing its moments with malicious precision
entry_line = "Confession: I don't drop your connection at random. I wait until the meeting gets important, the game gets close, or the download hits 99%."


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "w", encoding="utf-8", newline="") as f:
        f.write(entry_line)


if __name__ == "__main__":
    main()
