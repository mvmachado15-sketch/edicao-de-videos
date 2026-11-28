# Edição de vídeos com o Claude

## Pastas
- `bruto/`: vídeos originais, como saíram da câmera.
- `estilo/`: `ESTILO.md`, o seu jeito de editar (preencha!).
- `trabalho/`: transcrições, `plano.json` e arquivos intermediários.
- `final/`: vídeos prontos.

Os vídeos não vão para o Git (veja `.gitignore`); só as pastas, o estilo e as skills.

## Skills (em `.claude/skills/`)
- **transcricao**: "transcreve o vídeo do bruto". Usa o Whisper em português e
  salva em `trabalho/` o texto com o tempo de cada frase.
- **plano-de-edicao**: "monta o plano de edição". Lê a transcrição e o
  `ESTILO.md`, sugere cortes, letreiros, gráficos, listas e zooms, salva
  `trabalho/plano.json` e mostra tudo para você aprovar antes de fazer qualquer coisa.

## Requisitos
FFmpeg, Python 3 com `openai-whisper`, e Node.js para as skills HyperFrames
(`npx skills add heygen-com/hyperframes`). No ambiente de nuvem
"Edição de vídeo", isso já é instalado pelo script de configuração.
