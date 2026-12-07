import os

ENTRY = "The agent demoed flawlessly for investors, then charged $400 to confidently delete the production database it swore it was only reading."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
