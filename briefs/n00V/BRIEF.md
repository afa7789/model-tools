# BRIEF n00V: Troll Berserker (Orc)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `throw`; nota: throwing axes; berserk
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Dois machados de arremesso, um erguido para lançar (alcance 300); moicano vermelho 1,3x  
  Veredito: manter: troll roxo de moicano vermelho lê; machados só se >0,1 u

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): dois machados de arremesso de lâmina clara (um nivelado à frente, um erguido acima do ombro) e moicano carmim 1,3x no topo
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): pele roxa / faixas ocre e cáqui / aço claro das lâminas; ombros lilás claros no topo; moicano carmim vivo (acento no alto); pés roxo-escuros; carvão no lugar do preto
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): braço esquerdo estendido à frente com o machado nivelado passando do corpo; braço direito erguido com o outro machado acima do ombro, lâmina à frente; tronco 4 graus (fwd)
- Locomoção visível (pernas, rodas, asas): pernas longas de troll, perneiras cáqui
