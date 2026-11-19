# BRIEF n00Z: Chaos Champion (Chaos)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop_2h+slice_2h+spin_2h`; nota: two-hand blade overhead; war cry aura
- Papel: **shoulder** -> colunas idle/walk de data/unit_anim.tsv = `idle_shoulder` / `walk_shoulder`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Chifres do elmo 1,6x, abertos para os lados e em creme (hoje marrons e curtos): dão largura em planta e separam do Warrior  
  Veredito: manter: idem n009; lâmina no ombro (idle 2) entra junto
- [S, impacto 3] Fio da lâmina das costas em verde vivo (o verde dos olhos promovido, como o ícone faz); lâmina apoiada no ombro apontando para trás  
  Veredito: manter: preto chapado some na sombra do chão

## Par confundível
| `n009` ~ `n00Z` | iguais (preto + laranja) | `n009` elmo liso com viseira vermelha, foice creme à frente; `n00Z` chifres creme 1,6x e lâmina de fio verde no ombro |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): chifres creme 1,6x abertos para os lados no elmo + lâmina larga de fio verde vivo apoiada na ombreira direita, apontando para trás e para cima (56 graus)
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): azul-petróleo (elmo, ombreiras, costas, braçais; cone do elmo um tom acima) / pele laranja / dourado nas bordas; chifres creme; acento = fio verde da lâmina e olhos verdes (o concept mostra); botas marrom-escuras; sem preto chapado
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): shoulder: a direita segura o cabo à frente do peito, a lâmina deita na ombreira direita; a esquerda pende e balança no walk; tronco ereto
- Locomoção visível (pernas, rodas, asas): pernas (botas e grevas escuras, coxas laranja)
