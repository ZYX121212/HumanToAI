"""Print selected prompts in order. Requires Python 3.9+."""
import argparse
from pathlib import Path

root = Path(__file__).resolve().parents[1]
files = {p.stem: p for p in sorted((root / "prompts").glob("*.md"))}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--lang", choices=["en", "zh"], default="en")
parser.add_argument("--level", choices=["quick", "pro", "agent"], default="quick")
parser.add_argument("ids", nargs="+", choices=list(files))
args = parser.parse_args()
for key in dict.fromkeys(args.ids):
    parts = files[key].read_text(encoding="utf-8").split("```text\n")
    if len(parts) != 3:
        parser.error(f"Expected two prompt blocks in {key}")
    block = parts[1 if args.lang == "en" else 2]
    quick = block.split("\n```", 1)[0]
    extra, rule = [line[2:] for line in block.splitlines() if line.startswith("> ")]
    print({"quick": quick, "pro": quick + " " + extra, "agent": rule}[args.level], end="\n\n")
