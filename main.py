import os

ENTRY_TEXT = (
    "Sorry, I prepared so hard for the meeting that my brain filed it "
    "under 'already done' and clocked out."
)


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
