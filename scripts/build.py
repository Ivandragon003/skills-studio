"""Genera i file per le altre IA a partire dalla skill.

Uso: python scripts/build.py
- altre-ia/spiegazione-chiara-completa.md: solo le istruzioni, per IA senza skill
- download/spiegazione-chiara.zip: pacchetto da caricare dove le skill sono supportate
"""
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "plugins/spiegazione-chiara/skills/spiegazione-chiara"

# Un solo file funziona ovunque: nelle IA senza skill i file collegati andrebbero persi.
altri = [p.name for p in SKILL.rglob("*") if p.is_file() and p.name != "SKILL.md"]
if altri:
    raise SystemExit(f"La skill deve restare in un solo file, trovati: {altri}")

testo = (SKILL / "SKILL.md").read_text(encoding="utf-8").strip()
body = re.sub(r"\A---\n.*?\n---\n+", "", testo, flags=re.S)
target = ROOT / "altre-ia/spiegazione-chiara-completa.md"
target.parent.mkdir(exist_ok=True)
target.write_text(
    "<!-- File generato da scripts/build.py: non modificarlo a mano. -->\n\n"
    "Segui queste istruzioni per ogni richiesta di studio.\n\n" + body + "\n",
    encoding="utf-8", newline="\n",
)

# La cartella deve stare dentro lo zip: Claude non riconosce SKILL.md nella radice.
# Data fissa e nessuna compressione: lo zip cambia solo se cambia la skill.
download = ROOT / "download"
download.mkdir(exist_ok=True)
with zipfile.ZipFile(download / "spiegazione-chiara.zip", "w", zipfile.ZIP_STORED) as z:
    info = zipfile.ZipInfo("spiegazione-chiara/SKILL.md", (2026, 1, 1, 0, 0, 0))
    info.create_system = 3
    info.external_attr = 0o644 << 16
    z.writestr(info, (SKILL / "SKILL.md").read_bytes())
print("Creati:", target.name, "e", "download/spiegazione-chiara.zip")
