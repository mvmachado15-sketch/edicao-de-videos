---
name: plano-de-edicao
description: Lê a transcrição em trabalho/ e o guia estilo/ESTILO.md, entende o assunto do vídeo e monta um plano de edição com cortes (pausas longas, repetições, retomadas) e com onde entram letreiros, gráficos, listas e zooms, cada um com início, fim e descrição. Salva em trabalho/plano.json e sempre mostra o plano para aprovação antes de criar qualquer coisa. Use quando a pessoa pedir plano de edição, sugestões de corte ou "o que fazer com esse vídeo".
---

# Plano de edição

Monta um plano de edição a partir da transcrição e do estilo da pessoa.
**Esta skill só planeja.** Ela não corta, não renderiza e não cria letreiros
até a pessoa aprovar o plano.

## Passos

1. **Transcrição.** Procure `trabalho/<nome>.transcricao.json`. Se não existir,
   use antes a skill `transcricao`.
2. **Estilo.** Leia `estilo/ESTILO.md`. Se estiver faltando ou ainda for o modelo
   em branco, avise a pessoa e siga com escolhas neutras, dizendo quais usou.
3. **Entenda o vídeo.** Leia a transcrição inteira e resuma em 2 ou 3 frases o
   assunto, o público e a estrutura (abertura, partes, fechamento).
4. **Candidatos a corte.** Rode, a partir da raiz do repositório:

   ```bash
   python3 .claude/skills/plano-de-edicao/scripts/candidatos.py trabalho/<nome>.transcricao.json
   ```

   O script lista pausas longas e frases repetidas. Use a lista como ponto de
   partida e revise com bom senso: mantenha pausas dramáticas ou intencionais e
   procure também retomadas que o script não pega ("não, pera, deixa eu falar
   de novo", frases abandonadas no meio, "é... é...").
   Ao cortar uma pausa, deixe uns 0,2 s de respiro de cada lado (ou o valor do ESTILO.md).
5. **Elementos visuais.** Com base no conteúdo e no ESTILO.md, marque:
   - `letreiro`: nome de pessoa, título de seção, termo importante;
   - `grafico`: quando a fala cita números, comparações ou tendências;
   - `lista`: quando a fala enumera itens ("três coisas: …");
   - `zoom`: ênfase, piada, momento importante (zoom de câmera no vídeo).
   Prefira menos elementos e mais certeiros, sem cobrir a fala inteira.
6. **Salve `trabalho/plano.json`** no formato abaixo.
7. **Mostre o plano para aprovação**, sempre, mesmo que ninguém peça: um resumo
   do assunto e uma tabela em ordem de tempo (tipo, início–fim, descrição,
   motivo), mais o tempo total cortado e a duração final estimada. Termine
   perguntando o que aprovar, mudar ou remover. **Não crie, corte nem renderize
   nada antes de um "aprovado" explícito.** Se a pessoa pedir mudanças, atualize
   o `plano.json` e mostre de novo.

## Formato de `trabalho/plano.json`

```json
{
  "video": "bruto/aula.mp4",
  "transcricao": "trabalho/aula.transcricao.json",
  "resumo": "Do que o vídeo trata, para quem, em 2-3 frases.",
  "status": "aguardando_aprovacao",
  "cortes": [
    {"id": "c1", "tipo": "pausa", "inicio": 12.40, "fim": 14.10,
     "descricao": "Silêncio de 1,7 s antes da introdução"},
    {"id": "c2", "tipo": "repeticao", "inicio": 31.02, "fim": 35.80,
     "descricao": "Primeira tentativa da frase; mantém a de 35,9 s"}
  ],
  "elementos": [
    {"id": "e1", "tipo": "letreiro", "inicio": 2.00, "fim": 5.50,
     "descricao": "Nome e função: 'Maria Silva, nutricionista'"},
    {"id": "e2", "tipo": "lista", "inicio": 60.0, "fim": 75.0,
     "descricao": "3 itens: sono, água, proteína (entram um por um)"},
    {"id": "e3", "tipo": "grafico", "inicio": 90.0, "fim": 98.0,
     "descricao": "Barras: 30% → 65% de aumento citado na fala"},
    {"id": "e4", "tipo": "zoom", "inicio": 120.0, "fim": 123.0,
     "descricao": "Zoom 115% no rosto na frase principal"}
  ],
  "estimativa": {"duracao_original": 300.0, "tempo_cortado": 42.5,
                 "duracao_final": 257.5}
}
```

- Tempos em segundos, referentes ao vídeo **original**.
- `tipo` de corte: `pausa`, `repeticao`, `retomada` ou `outro`.
- `tipo` de elemento: `letreiro`, `grafico`, `lista` ou `zoom`.
- Depois da aprovação, mude `status` para `"aprovado"`. Só então outras skills
  (por exemplo, HyperFrames para os letreiros e gráficos) podem usar o plano.
