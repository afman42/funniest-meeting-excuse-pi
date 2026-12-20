import os

TEXT = (
    "Sorry, I prepared so hard for the meeting that my brain filed it "
    "under 'already done' and clocked out."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
