#!/usr/bin/env python3
"""Instala as skills de carreira globalmente, sem Git ou login."""
from pathlib import Path
import argparse
import os
import sys
import re
from urllib.request import urlopen
from urllib.error import URLError

ROOT = Path(__file__).resolve().parent
HOME = Path.home()
BASE = "https://raw.githubusercontent.com/nickkjj/career-skill-kit/main/skills/"
NAMES = ["carreira-" + name for name in (
    "buscar-vagas", "analisar-vaga", "mapear-requisitos", "competencias",
    "posicionamento", "curriculo", "cover-letter", "linkedin", "networking",
    "candidaturas", "estudos", "portfolio", "entrevistas", "internacional", "startup")]
MAX_BYTES = 128 * 1024

def load_skills():
    local = all((ROOT / "skills" / name / "SKILL.md").is_file() for name in NAMES)
    data = {}
    for name in NAMES:
        if local:
            raw = (ROOT / "skills" / name / "SKILL.md").read_bytes()
        else:
            with urlopen(BASE + name + "/SKILL.md", timeout=30) as response:
                raw = response.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("Arquivo muito grande: " + name)
        text = raw.decode("utf-8")
        parts = text.split("---", 2)
        if len(parts) != 3 or parts[0].strip() or not re.search(
            r"(?m)^name:\s*" + re.escape(name) + r"\s*$", parts[1]
        ) or not re.search(r"(?m)^description:\s*\S", parts[1]):
            raise ValueError("Metadados invalidos: " + name)
        data[name] = raw
    return data

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("agent", nargs="?", default="all", choices=["all", "claude", "antigravity", "codex"])
    parser.add_argument("--scope", choices=["user", "project"], default="user")
    parser.add_argument("--update", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.scope == "user":
        destinations = {
            "claude": Path(os.environ.get("CLAUDE_CONFIG_DIR", str(HOME / ".claude"))).expanduser() / "skills",
            "antigravity": HOME / ".gemini" / "config" / "skills",
            "codex": HOME / ".agents" / "skills",
        }
    else:
        if not all((ROOT / "skills" / name / "SKILL.md").is_file() for name in NAMES):
            parser.error("--scope project requer o pacote ZIP extraido")
        destinations = {"claude": ROOT / ".claude" / "skills", "antigravity": ROOT / ".agents" / "skills", "codex": ROOT / ".agents" / "skills"}
    folders = list(dict.fromkeys(destinations.values())) if args.agent == "all" else [destinations[args.agent]]
    # Validate all sources before changing any destination.
    try:
        data = load_skills()
        for folder in folders:
            print("Destino:", folder)
            for name, raw in data.items():
                dst = folder / name / "SKILL.md"
                if dst.is_symlink() or not dst.resolve().is_relative_to(folder.resolve()):
                    raise ValueError("Caminho invalido: " + str(dst))
                if dst.exists() and dst.read_bytes() == raw:
                    print("OK", dst)
                    continue
                if dst.exists() and not args.update:
                    print("PRESERVADO (use --update para substituir):", dst)
                    continue
                print("INSTALAR", dst)
                if not args.dry_run:
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    dst.write_bytes(raw)
    except (URLError, OSError, ValueError) as exc:
        sys.exit("Falha: " + str(exc))
    print("Concluido. Abra uma nova sessao do agente.")

if __name__ == "__main__":
    main()
