"""Preview or apply a reviewed selection to one AGENTS.md. Python 3.9+."""
import argparse
import difflib
import hashlib
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
catalog = json.loads((root / 'manifest.json').read_text(encoding='utf8'))
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('project', type=Path)
parser.add_argument('--lang', choices=['en', 'zh'], default='en')
parser.add_argument('--apply', action='store_true')
mode = parser.add_mutually_exclusive_group(required=True)
mode.add_argument('--ids', nargs='+', choices=sorted(catalog['prompts']))
mode.add_argument('--remove', action='store_true')
args = parser.parse_args()
target = args.project / 'AGENTS.md'
if not args.project.is_dir() or target.is_symlink() or (target.exists() and not target.is_file()):
    parser.error('Choose a project directory with a regular or absent AGENTS.md')
original = target.read_bytes() if target.exists() else None
text = (original or b'').decode('utf8')
nl = '\r\n' if '\r\n' in text else '\n'
start, end = '<!-- HumanToAI:begin', '<!-- HumanToAI:end -->'
match = re.search(r'(?m)^<!-- HumanToAI:begin sha256=([0-9a-f]{64}) -->\r?\n(.*?)^<!-- HumanToAI:end -->(?=\r?$)', text, re.S)
if 'HumanToAI:' in text:
    if text.count('HumanToAI:') != 2 or not match:
        parser.error('Ambiguous managed section. Review manually.')
    if hashlib.sha256(match[2].encode()).hexdigest() != match[1]:
        parser.error('Local changes in managed section. Merge manually and preserve edits.')
block = ''
if not args.remove:
    ids = list(dict.fromkeys(args.ids))
    body = [f"<!-- ZYX121212/HumanToAI v{catalog['version']} {args.lang} {','.join(ids)} -->"]
    for key in ids:
        body.append('- ' + catalog['prompts'][key]['rule'][args.lang])
    payload = nl.join(body) + nl
    block = f'{start} sha256={hashlib.sha256(payload.encode()).hexdigest()} -->{nl}{payload}{end}'
if match:
    updated = text[:match.start()] + block + text[match.end():]
elif block:
    updated = text + (nl if text and not text.endswith('\n') else '') + block + nl
else:
    updated = text
if updated == text:
    print('No changes.')
else:
    print(''.join(difflib.unified_diff(text.splitlines(True), updated.splitlines(True),
                                       fromfile=str(target), tofile=str(target))))
    if args.apply:
        if target.is_symlink() or (target.read_bytes() if target.exists() else None) != original:
            parser.error('Target changed during review.')
        with target.open('xb' if original is None else 'wb') as out:
            out.write(updated.encode())
