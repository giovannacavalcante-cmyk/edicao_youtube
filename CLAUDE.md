# Edição de vídeos do YouTube

Projeto de edição de vídeos do canal. Fale sempre em português, em linguagem simples.

## Fluxo de cada vídeo
1. A pessoa anexa os arquivos (câmeras já alinhadas no CapCut + áudio do microfone) → salve em `bruto/<nome>/` como `cam-a.mp4`, `cam-b.mp4`, `audio.wav`.
2. Skill **transcricao**: confere a sincronia pelo som, transcreve (Whisper turbo) e gera legendas bilíngues pt/en.
3. Plano com a skill **plano-de-edicao**. Nada é criado antes da aprovação do plano.
4. Edição: cortes com FFmpeg e grafismos com HyperFrames, seguindo `estilo/ESTILO.md`. Renderize primeiro um preview em baixa resolução para aprovação e só depois a versão final em `final/`.
5. Entrega (regra abaixo).
6. Ao final, proponha atualizar `estilo/ESTILO.md` com as preferências que a pessoa mostrou nos ajustes e faça commit e push.

## Regra de entrega do vídeo final
- Entregue o vídeo final **pela própria conversa**, enviando o arquivo de `final/` para a pessoa baixar (com SendUserFile, display "attach").
- **Não** envie o vídeo para o Google Drive. A pessoa baixa e coloca na pasta Final do Drive por conta própria.
- Antes de enviar, confirme a duração e a resolução com `ffprobe` e diga o tamanho do arquivo.

## Onde fica cada coisa
- GitHub (este repositório): skills, `estilo/` (ESTILO.md, referências, assets). Commit e push quando mudarem.
- Fora do GitHub: `bruto/`, `trabalho/` e `final/` (vídeos grandes, ignorados pelo .gitignore).
- O Google Drive (pasta "Edição com IA") é o acervo pessoal da pessoa; não puxe vídeos de lá.

## Economia
Uma sessão por vídeo. Peça os ajustes do plano numa única rodada. Evite renderizar a versão final antes do preview aprovado.
