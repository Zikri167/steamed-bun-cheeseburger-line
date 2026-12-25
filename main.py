from pathlib import Path

# Verified cheeseburger entry
line = "Salt thin juicy 45g beef patty, sear 40s/side, lay melty American cheese, in soft steamed bun, 2 pickles, diced onion, 5ml ketchup, 2ml mustard, wrap 1 minute."

try:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
except OSError:
    Path("./entry.txt").write_text(line + "\n", encoding="utf-8")
