# BRIEF o00F: Infostealer (Orc)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `cast_shoot`; nota: flings from eye amulet
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [M, impacto 3] Capa de ombros larga com barra rasgada e remendos, e capuz fundo pontudo (ícone), no lugar do cilindro cinza das costas  
  Veredito: manter: não verificada na partida (só sheet)
- [M, impacto 2] Amuleto-olho grande no peito em laranja vivo (a nota de anim: "flings from eye amulet")  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): amuleto-olho grande no peito (íris laranja viva, aro dourado, pupila em fenda), no centro; capa de ombros larga de barra rasgada com capuz fundo pontudo POR CIMA do cilindro das costas (que fica: decisão do usuário)
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): capa vinho-marrom / corpo carvão / pele tijolo-escuro; capuz marrom-claro (topo claro); remendos ocre; laranja vivo no amuleto e na boca do funil (acento no alto); cilindro cinza; nada de preto chapado
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): mão direita segura o cajado-funil inclinado à frente, boca acesa à frente do ombro; mão esquerda pende e balança (dela sai o cast_shoot); tronco reto (caster)
- Locomoção visível (pernas, rodas, asas): pernas carvão com botas tijolo-escuro
