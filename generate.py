import sys
from pathlib import Path

if len(sys.argv) != 2:
    raise SystemExit("Usage: python generate.py <program-name>")

program_name = sys.argv[1]
pseudo_file = Path(__file__).resolve().parent / f"{program_name}.pseudo"
commands = [
    line.strip()
    for line in pseudo_file.read_text(encoding="utf-8").splitlines()
    if line.strip() and not line.strip().startswith("#")
]

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "VelatoPy"))

from velato_note_suggestion_tool import VelatoNoteSuggestionTool

converter = VelatoNoteSuggestionTool(root_note="C4")

converter.convert_to_midi(commands, "output.mid")
