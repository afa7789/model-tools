# BRIEF n005: Warlock (Human)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `shoot_1h`; nota: revolver in right hand, glass flask in left; gas mask and trench coat, no skull staff
- Papel: **fwd** -> colunas idle/walk de data/unit_anim.tsv = `idle_fwd` / `walk_fwd`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 3] Lapelas largas e forro do casaco em vinho (ícone) e casaco em carvão no lugar do preto  
  Veredito: manter: preto com roxo: some na sombra; carvão + vinho confirmado
- [S, impacto 2] Lentes hexagonais vermelhas 2x; frasco da mão esquerda 1,5x com líquido laranja vivo, erguido  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): frasco grande de líquido laranja vivo erguido à frente na mão esquerda + revólver curto e grosso (0,66 m do pulso à boca; era 1,2 m e tirava o corpo do disco) apontado à frente na direita; gola e lapelas largas em vinho.
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): primário carvão do sobretudo (45454F, ombros 64646F, topo da máscara 7A7A88); secundário vinho de gola, lapelas e forro (8A2740 / 641E32); terciário metal claro do revólver; acentos = líquido laranja (FF7A10) no alto e lentes hexagonais vermelhas.
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): antebraço direito nivelado à frente com o revólver; esquerdo dobrado para cima e à frente com o frasco na altura da cabeça; tronco do clipe (4 graus).
- Locomoção visível (pernas, rodas, asas): pernas (calça carvão escuro, botas) sob a barra do sobretudo.
