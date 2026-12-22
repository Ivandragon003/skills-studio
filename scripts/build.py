"""Genera i file per le altre IA a partire dalla skill.

Uso: python scripts/build.py
- altre-ia/spiegazione-chiara-completa.md: tutto in un file, per IA senza skill
- download/spiegazione-chiara.zip: pacchetto da caricare dove le skill sono supportate
"""
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "plugins/spiegazione-chiara/skills/spiegazione-chiara"
REFS = ["informatica", "machine-learning", "matematica", "analisi", "algebra-geometria",
        "probabilita-statistica", "matematica-discreta"]


def read(path):
    return path.read_text(encoding="utf-8").strip()


presenti = {p.stem for p in (SKILL / "references").glob("*.md")}
if presenti != set(REFS):
    raise SystemExit(f"Aggiorna REFS, file diversi: {presenti ^ set(REFS)}")

body = re.sub(r"\A---\n.*?\n---\n+", "", read(SKILL / "SKILL.md"), flags=re.S)
out = (
    "<!-- File generato da scripts/build.py: non modificarlo a mano. -->\n\n"
    "Segui queste istruzioni per ogni richiesta di studio. Dove trovi "
    "`references/nome.md`, leggi la sezione con lo stesso nome in fondo a questo file.\n\n"
    + body + "\n"
)
for name in REFS:
    out += f"\n---\n\n<!-- references/{name}.md -->\n\n" + read(SKILL / "references" / f"{name}.md") + "\n"

target = ROOT / "altre-ia/spiegazione-chiara-completa.md"
target.parent.mkdir(exist_ok=True)
target.write_text(out, encoding="utf-8", newline="\n")

# Data fissa e nessuna compressione: lo zip cambia solo se cambia la skill.
download = ROOT / "download"
download.mkdir(exist_ok=True)
with zipfile.ZipFile(download / "spiegazione-chiara.zip", "w", zipfile.ZIP_STORED) as z:
    for path in sorted(SKILL.rglob("*.md"), key=lambda p: p.relative_to(SKILL).as_posix()):
        info = zipfile.ZipInfo(path.relative_to(SKILL).as_posix(), (2026, 1, 1, 0, 0, 0))
        info.create_system = 3
        info.external_attr = 0o644 << 16
        z.writestr(info, path.read_bytes())
print("Creati:", target.name, "e", "download/spiegazione-chiara.zip")
