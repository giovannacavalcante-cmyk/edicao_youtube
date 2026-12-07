# Edição de vídeos do YouTube com Claude

## Pastas
| Pasta | O que vai | Salva no GitHub? |
|---|---|---|
| `estilo/` | `ESTILO.md`, referências (clips curtos e imagens), fontes, logos e músicas | ✅ |
| `.claude/skills/` | Skills `transcricao` e `plano-de-edicao` | ✅ |
| `bruto/` | Vídeo original a editar | ❌ (grande demais; guarde no Drive) |
| `trabalho/` | Transcrição e `plano.json` | ❌ |
| `final/` | Vídeo pronto | ❌ (baixe e guarde no Drive) |

## Fluxo
1. Coloque o vídeo em `bruto/` (anexe na conversa).
2. "transcreve o vídeo" → skill **transcricao** (Whisper turbo, local).
3. "faz o plano de edição" → skill **plano-de-edicao** (mostra o plano para aprovação).
4. Com o plano aprovado, a edição é feita com HyperFrames (preview primeiro, depois a versão final).
5. O vídeo final é entregue pela conversa: você baixa e coloca na pasta Final do Drive.
6. As preferências aprendidas vão para o `ESTILO.md`.

Whisper, o modelo turbo e o HyperFrames são instalados pelo script de preparação do ambiente.
