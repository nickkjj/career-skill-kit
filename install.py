#!/usr/bin/env python3
"""Instala as skills de carreira localmente, sem rede, sem alterar configuracoes."""
from pathlib import Path
import argparse
import os
import shutil
import sys

ROOT = Path(__file__).resolve().parent
HOME = Path.home()
p = argparse.ArgumentParser(description=__doc__)
p.add_argument("agent", nargs="?", default="all", choices=["all","claude","antigravity","codex"])
p.add_argument("--scope", choices=["user","project"], default="user")
p.add_argument("--update", action="store_true")
p.add_argument("--dry-run", action="store_true")
a = p.parse_args()
if a.scope == "user":
    destinations = {
        "claude": Path(os.environ.get("CLAUDE_CONFIG_DIR", str(HOME / ".claude"))).expanduser() / "skills",
        "antigravity": HOME / ".gemini" / "config" / "skills",
        "codex": HOME / ".agents" / "skills",
    }
else:
    destinations = {"claude": ROOT / ".claude" / "skills", "antigravity": ROOT / ".agents" / "skills", "codex": ROOT / ".agents" / "skills"}
folders = list(dict.fromkeys(destinations.values())) if a.agent == "all" else [destinations[a.agent]]
sources = sorted((ROOT / "skills").glob("*/SKILL.md"))
if len(sources) != 15:
    sys.exit("Esperado: 15 skills na pasta skills/")
for folder in folders:
    print("Destino:", folder)
    for src in sources:
        dst = folder / src.parent.name / "SKILL.md"
        if not src.resolve().is_relative_to(ROOT) or not dst.resolve().is_relative_to(folder.resolve()):
            sys.exit("Caminho fora do diretorio permitido")
        if dst.exists() and dst.read_bytes() == src.read_bytes():
            print("OK", dst)
            continue
        if dst.exists() and not a.update:
            print("PRESERVADO (use --update para substituir):", dst)
            continue
        print("INSTALAR", dst)
        if not a.dry_run:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
print("Concluido. Abra uma nova sessao do agente.")
