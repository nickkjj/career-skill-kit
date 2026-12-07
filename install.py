#!/usr/bin/env python3
"""Sincroniza as skills do projeto, sem rede."""
from pathlib import Path
import argparse, shutil, sys

ROOT = Path(__file__).resolve().parent
p = argparse.ArgumentParser(description=__doc__)
p.add_argument("agent", nargs="?", default="all", choices=["all","claude","antigravity","codex"])
p.add_argument("--update", action="store_true")
p.add_argument("--dry-run", action="store_true")
a = p.parse_args()
folders = [".claude/skills", ".agents/skills"] if a.agent == "all" else [".claude/skills" if a.agent == "claude" else ".agents/skills"]
sources = sorted((ROOT / "skills").glob("*/SKILL.md"))
if len(sources) != 15:
    sys.exit("Esperado: 15 skills na pasta skills/")
for folder in folders:
    for src in sources:
        dst = ROOT / folder / src.parent.name / "SKILL.md"
        if not src.resolve().is_relative_to(ROOT) or not dst.resolve().is_relative_to(ROOT):
            sys.exit("Caminho fora do projeto")
        if dst.exists() and dst.read_bytes() == src.read_bytes():
            print("OK", dst.relative_to(ROOT))
            continue
        if dst.exists() and not a.update:
            print("PRESERVADO", dst.relative_to(ROOT))
            continue
        print("SINCRONIZAR", dst.relative_to(ROOT))
        if not a.dry_run:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
