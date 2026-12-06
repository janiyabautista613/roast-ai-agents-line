import os

LINE = "Your AI agent never sleeps, never eats, never takes a day off \u2014 it just needs a human on standby to approve every decision it was hired to make."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
