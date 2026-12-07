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
   - `gancho`: abertura com a pergunta-tema em letreiro e imagem em preto e branco, virando para colorido quando a resposta começa (quando o ESTILO.md pedir).
   - `identificacao`: lower third com nome e cargo do falante, logo após o gancho. Pergunte nome e cargo se não souber.
   Respeite a frequência e o estilo do ESTILO.md.
4. **Ângulos de câmera.** Se houver `cam-a` e `cam-b` em `bruto/<nome>/`, monte a sequência de `angulos`: troque de ângulo a cada ~8 a 10 s, de preferência na mudança de ideia ou depois de um corte (a troca esconde o corte). Com uma câmera só, sugira punch-in (zoom seco de 10 a 15%) nos mesmos pontos.
5. **Legendas.** As legendas bilíngues vêm dos blocos `legendas` da transcrição e entram no vídeo inteiro. Não liste cada bloco no plano; só registre `"legendas": "bilingue"` e qualquer trecho onde elas devam sumir (por exemplo, quando o letreiro do gancho já mostra o texto).

## Saída: trabalho/plano.json
```json
{
  "video": "arquivo.mp4",
  "resumo": "…",
  "status": "aguardando_aprovacao",
  "cortes": [{"id": "c1", "tipo": "pausa|repeticao|retomada|vicio", "inicio": 12.40, "fim": 14.10, "descricao": "…", "texto": "trecho cortado"}],
  "angulos": [{"inicio": 0.0, "fim": 9.5, "camera": "cam-a"}, {"inicio": 9.5, "fim": 18.0, "camera": "cam-b"}],
  "legendas": "bilingue",
  "elementos": [{"id": "e1", "tipo": "gancho|identificacao|letreiro|grafico|lista|zoom", "inicio": 30.0, "fim": 34.5, "descricao": "…", "conteudo": "texto/dados exibidos"}]
}
```
Os tempos são em segundos do vídeo **original**.

## Aprovação
Depois de salvar, mostre o plano para a pessoa em tabelas simples (Cortes, Ângulos e Elementos, com tempos em mm:ss), mais o tempo total removido e a duração final estimada. Pergunte o que ela aprova, remove ou ajusta. Atualize o plano.json com as mudanças e só marque `"status": "aprovado"` quando ela confirmar. Nada é criado antes disso.
