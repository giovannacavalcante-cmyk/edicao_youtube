---
name: transcricao
description: Transcreve em português o vídeo bruto da pasta bruto/ usando Whisper local (gratuito) e salva em trabalho/ o texto com o tempo de início e fim de cada frase. Use sempre que a pessoa pedir para transcrever, legendar, "tirar o texto" ou preparar a transcrição de um vídeo do YouTube, ou quando outra etapa (como o plano de edição) precisar da transcrição e ela ainda não existir.
---

# Transcrição de vídeo

Os vídeos ficam em `bruto/`, e a transcrição vai para `trabalho/`. As duas pastas ficam na raiz do repositório.

## Passos

1. Liste os vídeos e áudios em `bruto/`. Se houver mais de um e a pessoa não disse qual, pergunte qual usar. Se não houver nenhum, peça para ela colocar o arquivo lá.
2. Rode (o modelo `turbo` é o padrão: rápido e bom em português):
   ```bash
   /home/user/.venv-whisper/bin/python .claude/skills/transcricao/scripts/transcrever.py "bruto/<arquivo>" trabalho
   ```
   No CPU, cada minuto de vídeo leva cerca de 1 a 2 minutos. Para vídeos longos, rode em segundo plano e avise a pessoa.
3. O script gera dois arquivos:
   - `trabalho/<nome>_transcricao.txt`: uma frase por linha, no formato `[hh:mm:ss.mmm --> hh:mm:ss.mmm] texto`. É para a pessoa ler.
   - `trabalho/<nome>_transcricao.json`: as frases com `inicio`, `fim` e `texto`, e o tempo de cada palavra. É o arquivo que o plano-de-edicao usa.
4. Mostre as primeiras linhas e o número de frases. Aponte trechos que parecem errados, como nomes próprios ou termos técnicos, para a pessoa corrigir no .txt se quiser.

O Whisper às vezes inventa texto em trechos de silêncio ou música, como "Obrigado por assistir". Avise a pessoa quando aparecer algo assim.
