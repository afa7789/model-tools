# BRIEF n02J: Goliath (Mech)

## Na partida
- Altura: 1.43 u = ~31 pixels de jogo (~43 px a 720p). `UNIT_HEIGHT=1.43` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~6% da altura dele (num bípede de 2,7 m: 0.17 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `walker`; ataque `keyed_shoot+keyed_fire`; nota: twin arm cannons + missile rack; stomp kick as the spell
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [M, impacto 3] Visor alto 2x em amarelo vivo com duas barras (ícone) e faixas de alerta amarelas no topo do casco  
  Veredito: manter, sobe: lendária igual ao h099 na partida: visor amarelo + faixas no topo
- [M, impacto 2] Rack de mísseis aparente nas costas (a nota de anim cita; a sheet não mostra)  
  Veredito: manter

## Par confundível
| `h099` ~ `n02J` | iguais (andador cinza com canhão): par novo | `n02J` visor amarelo alto e faixas de alerta no topo; `h099` ferrugem escuro |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): visor amarelo alto de duas barras que dá a volta na cabeça + faixas de alerta amarelo/carvão no topo do casco (peça de topo da lendária, sem ganhar altura); rack de mísseis com ogivas claras nas costas
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): ferro cinza médio (casco) / cinza claro (canhões) / cinza escuro (pés, rack); latão nos tanques dos flancos; acento: amarelo do visor e das faixas; nenhum quase preto
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem braços; dois canhões erguidos nos ombros, mesma direção e mesmos ossos `barrel.*` de antes, 2x mais grossos
- Locomoção visível (pernas, rodas, asas): duas pernas dobradas (andador)
