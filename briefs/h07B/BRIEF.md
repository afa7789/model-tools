# BRIEF h07B: Sorceress (Elf)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `cast_shoot`; nota: staff swing bolt; heal
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 2] Cabelo longo e liso em louro-claro caindo pelas costas (ícone): visto de cima o cabelo é a maior superfície  
  Veredito: manter: manto vermelho vivo sobre disco: R15 do passe 1 confirmado (vinho); cabelo louro por cima ok
- [S, impacto 2] Cristal ciano do cajado 2x (ícone de Lightning Staff) e cajado inclinado à frente  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): cabelo longo e liso louro-claro, do topo da cabeça até o quadril pelas costas (a maior superfície clara vista de cima), mais o cajado inclinado à frente com cristal ciano grande entre bobinas de cobre
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): vestido vinho-ameixa escuro (primário), cabelo louro-claro (secundário, topo claro), barra e cinto dourados e bobinas de cobre (terciário); acento saturado = cristal ciano do cajado, no alto e à frente
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): mão esquerda segura o cajado inclinado à frente (ponta de baixo atrás, cristal à frente e acima do ombro); mão direita baixa ao lado da saia; tronco ereto
- Locomoção visível (pernas, rodas, asas): duas pernas sob a barra da saia, que acompanha o passo
