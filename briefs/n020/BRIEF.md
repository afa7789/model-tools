# BRIEF n020: Royal Assassin (Nightelf)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `dual_stab`; nota: two daggers, one in each hand
- Papel: **stealth** -> colunas idle/walk de data/unit_anim.tsv = `idle_stealth` / `walk_stealth`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Duas adagas cruzadas à frente e um crescente de prata no topo do capuz (ícone de One with the Shadows mostra a lua)  
  Veredito: manter: idem
- [S, impacto 1] Capa teal 1,2x mais larga atrás (trapézio em planta)  
  Veredito: manter

## Par confundível
| `e001` ~ `e003` ~ `e004` e o resto do Nightelf | 9 vultos iguais | uma cor de topo por unidade: `e001` capuz alto cinza-claro, `e003` rabo de cavalo azul, `e004` pluma branca e arco lunar claro; `n020` crescente de prata |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): cor de topo: crescente de prata em pé no alto do capuz (plano do perfil, 0,24 m de espessura); à frente: duas adagas largas de prata cruzadas, passando do corpo
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): capuz e túnica ameixa-escuro 0x3E3558 (primário) / capa teal 0x2E7A70 1,2x em trapézio (secundário) / couraça e ganchos prata; topo: crescente 0xDDE2EC; lâminas 0xD2D7E2; botas ameixa; sem preto chapado
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): stealth: cotovelos dobrados, punhos à frente do peito, as duas adagas (0,26 m de largura) cruzadas à frente apontando para a frente; sem agachar (a inclinação de 12 graus vem do clipe)
- Locomoção visível (pernas, rodas, asas): pernas e botas à vista, capa macia acompanha as coxas
