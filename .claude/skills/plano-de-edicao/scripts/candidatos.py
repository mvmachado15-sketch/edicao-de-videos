#!/usr/bin/env python3
"""Lista candidatos a corte a partir de trabalho/<nome>.transcricao.json.

- pausas: silêncios entre palavras/frases maiores que --pausa segundos
- repeticoes: frases vizinhas muito parecidas (sinal de retomada)

Só sugere; quem decide o plano é a skill, com aprovação da pessoa.
Uso: candidatos.py trabalho/video.transcricao.json [--pausa 1.2] [--similar 0.6]
"""
import argparse
import json
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path


def normalizar(t: str) -> str:
    return re.sub(r"[^\w\s]", "", t.lower()).strip()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("transcricao", type=Path)
    ap.add_argument("--pausa", type=float, default=1.2)
    ap.add_argument("--similar", type=float, default=0.6)
    args = ap.parse_args()

    dados = json.loads(args.transcricao.read_text(encoding="utf-8"))
    frases = dados["frases"]

    # Pausas: usa os tempos das palavras quando houver; senão, os das frases.
    marcas = []
    for f in frases:
        if f.get("palavras"):
            marcas += [(p["inicio"], p["fim"]) for p in f["palavras"]]
        else:
            marcas.append((f["inicio"], f["fim"]))
    marcas.sort()
    pausas = []
    for (_, fim_ant), (ini, _) in zip(marcas, marcas[1:]):
        if ini - fim_ant >= args.pausa:
            pausas.append({"inicio": round(fim_ant, 3), "fim": round(ini, 3),
                           "duracao": round(ini - fim_ant, 2)})

    # Repetições: compara cada frase com as duas seguintes.
    repeticoes = []
    for i, f in enumerate(frases):
        a = normalizar(f["texto"])
        for j in (i + 1, i + 2):
            if j >= len(frases) or not a:
                continue
            b = normalizar(frases[j]["texto"])
            r = SequenceMatcher(None, a, b).ratio()
            # também pega frase que começa igual à seguinte (retomada)
            prefixo = len(a) >= 12 and b.startswith(a[: max(12, len(a) // 2)])
            if r >= args.similar or prefixo:
                repeticoes.append({
                    "descartar": {"inicio": f["inicio"], "fim": f["fim"],
                                  "texto": f["texto"]},
                    "manter": {"inicio": frases[j]["inicio"],
                               "fim": frases[j]["fim"],
                               "texto": frases[j]["texto"]},
                    "semelhanca": round(r, 2),
                })
                break

    print(json.dumps({"pausas": pausas, "repeticoes": repeticoes},
                     ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
