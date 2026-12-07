---
name: plano-de-edicao
description: Lê a transcrição em trabalho/ e o guia estilo/ESTILO.md, entende o assunto do vídeo, sugere cortes (pausas longas, repetições, frases retomadas) e marca onde entram letreiros, gráficos, listas e zooms, com início, fim e descrição. Salva em trabalho/plano.json e mostra o plano para aprovação antes de criar qualquer coisa. Use quando a pessoa pedir plano de edição, roteiro de cortes, "o que cortar", sugestões de grafismos ou quiser começar a editar um vídeo já transcrito.
---

# Plano de edição

O objetivo é um plano claro que a pessoa aprova antes de qualquer edição. Esta skill **só planeja**. Ela não corta vídeo, não gera grafismos e não renderiza nada. Isso evita retrabalho caso a pessoa discorde do plano.

## Entradas
- A transcrição `trabalho/*_transcricao.json`. Se não existir, use antes a skill **transcricao**.
- O guia `estilo/ESTILO.md`, com o tom, as cores, a frequência de grafismos e o que evitar. Se não existir, avise a pessoa, siga um estilo neutro e sugira criar o arquivo.

## Como analisar
1. Leia a transcrição inteira e resuma em 2 ou 3 frases o assunto, o público e os pontos principais. Os grafismos devem reforçar esses pontos.
2. **Cortes**:
   - `pausa`: intervalo maior que ~0,8 s entre o fim de uma palavra e o início da próxima, calculado pelos tempos das palavras. Deixe ~0,15 s de folga em cada lado do corte.
   - `repeticao`: a mesma ideia dita duas vezes. Mantenha a melhor versão, geralmente a última.
   - `retomada`: frase começada, abandonada e recomeçada ("então o... então o que acontece é").
   - Também vícios de linguagem longos ("éé", "tipo assim") quando atrapalharem.
3. **Elementos visuais**, sempre com o tempo da fala correspondente:
   - `letreiro`: nome, título de seção ou frase de impacto.
   - `grafico`: números, comparações ou evolução ao longo do tempo.
   - `lista`: quando a pessoa enumera itens ("três motivos...").
   - `zoom`: ênfase, piada ou momento importante. Use pouco.
   Respeite a frequência e o estilo do ESTILO.md.

## Saída: trabalho/plano.json
```json
{
  "video": "arquivo.mp4",
  "resumo": "…",
  "status": "aguardando_aprovacao",
  "cortes": [{"id": "c1", "tipo": "pausa|repeticao|retomada|vicio", "inicio": 12.40, "fim": 14.10, "descricao": "…", "texto": "trecho cortado"}],
  "elementos": [{"id": "e1", "tipo": "letreiro|grafico|lista|zoom", "inicio": 30.0, "fim": 34.5, "descricao": "…", "conteudo": "texto/dados exibidos"}]
}
```
Os tempos são em segundos do vídeo **original**.

## Aprovação
Depois de salvar, mostre o plano para a pessoa em tabelas simples (Cortes e Elementos, com tempos em mm:ss), mais o tempo total removido e a duração final estimada. Pergunte o que ela aprova, remove ou ajusta. Atualize o plano.json com as mudanças e só marque `"status": "aprovado"` quando ela confirmar. Nada é criado antes disso.
