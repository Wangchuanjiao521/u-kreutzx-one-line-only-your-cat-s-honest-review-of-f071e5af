from pathlib import Path

ENTRY = 'Three stars: excellent lap, terrible door policy, and he keeps moving my laptop bed to type on it.'

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")
