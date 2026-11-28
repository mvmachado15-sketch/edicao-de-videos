#!/usr/bin/env python3
"""Transcreve um vídeo com o Whisper (português) e salva em trabalho/.

Uso: transcrever.py bruto/video.mp4 [--modelo small] [--saida trabalho]
"""
import argparse
import json
import sys
from pathlib import Path


def tempo(seg: float) -> str:
    h, resto = divmod(seg, 3600)
    m, s = divmod(resto, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("video", type=Path)
    ap.add_argument("--modelo", default="small")
    ap.add_argument("--saida", type=Path, default=Path("trabalho"))
    args = ap.parse_args()

    if not args.video.is_file():
        print(f"Arquivo não encontrado: {args.video}", file=sys.stderr)
        return 1

    import whisper  # importado aqui para o --help funcionar sem o Whisper

    modelo = whisper.load_model(args.modelo)
    resultado = modelo.transcribe(
        str(args.video), language="pt", word_timestamps=True, fp16=False
    )

    frases = []
    for s in resultado["segments"]:
        texto = s["text"].strip()
        if not texto:
            continue
        frases.append({
            "inicio": round(s["start"], 3),
            "fim": round(s["end"], 3),
            "texto": texto,
            "palavras": [
                {"inicio": round(w["start"], 3), "fim": round(w["end"], 3),
                 "palavra": w["word"].strip()}
                for w in s.get("words", [])
            ],
        })

    args.saida.mkdir(parents=True, exist_ok=True)
    txt = args.saida / f"{args.video.stem}.transcricao.txt"
    js = args.saida / f"{args.video.stem}.transcricao.json"

    txt.write_text(
        "".join(f"[{tempo(f['inicio'])} → {tempo(f['fim'])}] {f['texto']}\n"
                for f in frases),
        encoding="utf-8",
    )
    js.write_text(json.dumps({
        "video": str(args.video),
        "modelo": args.modelo,
        "idioma": "pt",
        "frases": frases,
    }, ensure_ascii=False, indent=2), encoding="utf-8")

    dur = frases[-1]["fim"] if frases else 0
    print(f"{len(frases)} frases, até {tempo(dur)}")
    print(f"Salvo: {txt}")
    print(f"Salvo: {js}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
