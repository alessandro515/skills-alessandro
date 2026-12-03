#!/usr/bin/env python3
"""Valida as skills do repositório.

Percorre <área>/<skill>/ (ignorando pastas que começam com "_" ou ".") e verifica:
  - existe um SKILL.md;
  - o frontmatter tem name, description e versao;
  - o name é igual ao nome da pasta;
  - o name está em minúsculas com hifens (letras, números e "-").

Uso:  python scripts/validar-skills.py
Sai com código 1 se encontrar algum problema.
"""

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
IGNORAR_NA_RAIZ = {"scripts"}
CAMPOS = ("name", "description", "versao")
PADRAO_NOME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def ignorada(pasta: Path) -> bool:
    return pasta.name.startswith(("_", "."))


def ler_frontmatter(arquivo: Path):
    texto = arquivo.read_text(encoding="utf-8-sig")
    linhas = texto.splitlines()
    if not linhas or linhas[0].strip() != "---":
        return None
    campos = {}
    for linha in linhas[1:]:
        if linha.strip() == "---":
            return campos
        m = re.match(r"^([A-Za-z_][\w-]*)\s*:\s*(.*)$", linha)
        if m:
            campos[m.group(1)] = m.group(2).strip().strip("\"'")
    return None  # frontmatter não foi fechado


def validar_skill(pasta: Path) -> list[str]:
    erros = []
    arquivo = pasta / "SKILL.md"
    if not arquivo.is_file():
        return ["falta o arquivo SKILL.md"]
    fm = ler_frontmatter(arquivo)
    if fm is None:
        return ["SKILL.md sem frontmatter válido (deve começar e terminar com '---')"]
    for campo in CAMPOS:
        if not fm.get(campo):
            erros.append(f"campo '{campo}' ausente ou vazio no frontmatter")
    nome = fm.get("name", "")
    if nome:
        if nome != pasta.name:
            erros.append(f"name '{nome}' diferente do nome da pasta '{pasta.name}'")
        if not PADRAO_NOME.match(nome):
            erros.append(f"name '{nome}' deve ter só minúsculas, números e hifens")
    if not PADRAO_NOME.match(pasta.name):
        erros.append(f"nome da pasta '{pasta.name}' deve ter só minúsculas, números e hifens")
    return erros


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    problemas = {}
    total = 0
    for area in sorted(p for p in RAIZ.iterdir() if p.is_dir()):
        if ignorada(area) or area.name in IGNORAR_NA_RAIZ:
            continue
        for skill in sorted(p for p in area.iterdir() if p.is_dir()):
            if ignorada(skill):
                continue
            total += 1
            erros = validar_skill(skill)
            if erros:
                problemas[f"{area.name}/{skill.name}"] = erros

    if problemas:
        print(f"Encontrados problemas em {len(problemas)} de {total} skill(s):\n")
        for caminho, erros in problemas.items():
            print(f"  {caminho}")
            for e in erros:
                print(f"    - {e}")
        return 1

    print(f"OK: {total} skill(s) validada(s), nenhum problema encontrado.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
