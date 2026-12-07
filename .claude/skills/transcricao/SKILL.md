---
name: transcricao
description: Prepara o material bruto de um vídeo (uma ou mais câmeras + áudio do microfone), confere se tudo está sincronizado pelo som, transcreve em português com Whisper local e gera legendas bilíngues (português + inglês) em blocos curtos com tempo exato. Use sempre que a pessoa pedir para transcrever, legendar, traduzir legendas, sincronizar câmeras/áudio ou começar a edição de um vídeo novo, ou quando o plano de edição precisar da transcrição e ela não existir.
---

# Transcrição e legendas bilíngues

## Como o material chega
Cada vídeo fica numa subpasta de `bruto/`, já alinhado na decupagem do CapCut e com a **mesma duração**:
```
bruto/<nome-do-video>/
  cam-a.mp4    ← ângulo principal (aberto)
  cam-b.mp4    ← segundo ângulo (fechado/lateral), se houver
  audio.wav    ← microfone limpo (melhor áudio)
```
Se vier só um arquivo de vídeo, ele é a `cam-a` e o áudio dele é usado. Se os nomes forem outros, pergunte qual é qual antes de renomear.

## Passos
1. **Conferir a sincronia** (rápido, sempre faça):
   ```bash
   /home/user/.venv-whisper/bin/python .claude/skills/transcricao/scripts/sincronizar.py bruto/<nome>/audio.wav bruto/<nome>/cam-*.mp4
   ```
   - Diferença até ±0,04 s (1 quadro): OK.
   - Diferença maior: avise a pessoa com o valor ("a cam-b está 1,3 s atrasada"). Ofereça corrigir com FFmpeg (`-itsoffset`, ou cortar o início) ou refazer a exportação no CapCut. Não siga para a edição com material desalinhado.
   - Se a confiança for baixa (<0,3), uma das câmeras pode estar sem som. Peça para a pessoa conferir.
2. **Transcrever** a partir do áudio limpo (`audio.wav`, ou a `cam-a` se não houver áudio separado):
   ```bash
   /home/user/.venv-whisper/bin/python .claude/skills/transcricao/scripts/transcrever.py bruto/<nome>/audio.wav trabalho
   ```
   No CPU, cada minuto de vídeo leva cerca de 1 a 2 minutos. Rode em segundo plano se o vídeo for longo.
   Isso gera `trabalho/audio_transcricao.txt` e `.json`. Renomeie para `<nome>_transcricao.*`. O JSON traz `frases`, com o tempo de cada palavra, e `legendas`, em blocos de 3 a 6 palavras com `pt` preenchido e `en` vazio.
3. **Revisar o português.** Corrija nomes próprios e termos técnicos (Precision Proof, rotulagem, QCS, Docs etc.) no campo `pt` dos blocos. O Whisper às vezes inventa texto no silêncio ("Obrigado por assistir"); remova esses blocos.
4. **Traduzir para o inglês.** Preencha `en` de cada bloco no JSON. Leia a frase inteira (vários blocos) para traduzir com sentido e depois divida a tradução pelos mesmos blocos, sem mudar `inicio` e `fim`. Use inglês natural e curto; o inglês pode ter menos palavras que o português.
5. **Gerar os arquivos de legenda:**
   ```bash
   /home/user/.venv-whisper/bin/python .claude/skills/transcricao/scripts/gerar_srt.py trabalho/<nome>_transcricao.json
   ```
   Isso gera `<nome>_legenda_pt.srt` e `<nome>_legenda_en.srt`, que também servem para subir no YouTube.
6. Mostre o resultado: a sincronia, o número de blocos e uma amostra de 5 blocos pt/en.

O visual das legendas (caixa branca para o português, caixa escura menor para o inglês) está em `estilo/ESTILO.md` e é aplicado na edição, não aqui.
