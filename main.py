"""Write the late excuse line to /output/entry.txt (make.fun text bounty)."""
import os

TEXT = "Sorry I'm late: I left early, remembered my keys at the station, my wallet at home, and my dignity somewhere in between."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
