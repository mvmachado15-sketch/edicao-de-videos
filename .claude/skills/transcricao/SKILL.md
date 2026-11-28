---
name: transcricao
description: Transcreve em português, com o Whisper local, o vídeo da pasta bruto/ e salva em trabalho/ o texto com o tempo de início e fim de cada frase. Use quando a pessoa pedir para transcrever, legendar ou "tirar o texto" de um vídeo bruto, ou antes de montar um plano de edição sem transcrição pronta.
---

# Transcrição

Transcreve um vídeo de `bruto/` com o Whisper, localmente e de graça, em português.

## Passos

1. **Escolha o vídeo.** Se a pessoa não disse qual, liste os vídeos em `bruto/`.
   Se houver só um, use esse. Se houver vários, pergunte qual (sugira o mais recente).
2. **Rode o script** a partir da raiz do repositório:

   ```bash
   PY=/opt/whisper-venv/bin/python; [ -x "$PY" ] || PY=python3
   "$PY" .claude/skills/transcricao/scripts/transcrever.py "bruto/<arquivo>"
   ```

   Opções úteis: `--modelo small` (padrão; bom equilíbrio), `--modelo medium`
   (mais preciso, bem mais lento), `--modelo tiny` (teste rápido).
   Em CPU, o `small` leva mais ou menos o tempo do próprio vídeo. Avise a pessoa
   antes de começar em vídeos longos.
3. **Confira o resultado** e mostre à pessoa as primeiras linhas de
   `trabalho/<nome>.transcricao.txt`, além de quantas frases e qual a duração total.

## O que é salvo em `trabalho/`

- `<nome>.transcricao.txt`: uma frase por linha, no formato
  `[00:01:02.340 → 00:01:05.120] texto da frase`. É para a pessoa ler.
- `<nome>.transcricao.json`: as mesmas frases com `inicio`, `fim` (em segundos),
  `texto` e as palavras com seus tempos. A skill `plano-de-edicao` usa este arquivo.

## Se der problema

- `No module named whisper`: o ambiente não foi configurado. Rode o script de
  configuração ou `pip install openai-whisper` num ambiente virtual.
- Vídeo sem áudio ou áudio muito baixo: o FFmpeg mostra o erro. Diga isso à pessoa
  em vez de entregar uma transcrição vazia.
- Nunca invente ou "corrija" falas. Erros de reconhecimento podem ser apontados,
  mas o texto salvo é o que o Whisper ouviu.
