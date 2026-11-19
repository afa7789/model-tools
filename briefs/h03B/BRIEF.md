# BRIEF h03B: Crusader (Human)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `mounted`; ataque `chop`; nota: mounted; heavy cleaver/machete blade in right hand held low, left hand on reins
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [S, impacto 3] Cutelo retangular largo 1,5x erguido à frente (os ícones de Bash e Hallowed Blade mostram um cutelo grande)  
  Veredito: manter: manta branca + vermelho: lê como cavaleiro, par B/C não separa; vinho confirmado
- [M, impacto 2] Manta do cavalo em creme com cruz escura (ícone de Blessing) cobrindo a garupa; casaco do cavaleiro de carmim para vinho  
  Veredito: manter

## Par confundível
| `h03B` ~ `h03C` | iguais (manta branca, vermelho) | `h03B` vinho + cutelo erguido; `h03C` barda dourada + estandarte |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): cutelo retangular largo (0,83 x 0,43 m, aço claro, face quase deitada, virada para cima) erguido à frente do cavaleiro, acima da cabeça do cavalo
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): baio do cavalo / vinho (casaco do cavaleiro) / creme (manta cobrindo a garupa, com cruz escura em vinho-carvão); topo claro = capacete de aço claro + manta creme; acento = lâmina clara do cutelo e ombreiras ocre; crina, cauda e botas em carvão (sem preto); sem debrum azul
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): cavaleiro montado, corpo a corpo: mão direita ergue o cutelo à frente e para cima (lâmina passa do pescoço do cavalo), mão esquerda na rédea; tronco ereto. Papel rider (idle_rider/walk_rider seguram os braços no descanso): pose modelada direto no descanso
- Locomoção visível (pernas, rodas, asas): quatro pernas do cavalo, cascos claros
