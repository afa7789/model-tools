# BRIEF e00J: Sage Druid (Nightelf)

## Na partida
- Altura: 1.00 u = ~22 pixels de jogo (~30 px a 720p). `UNIT_HEIGHT=1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.24 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `cast_shoot`; nota: model is a robed druid with a crook staff (unit_anim.tsv said bear form): staff bolt
- Papel: **caster** -> colunas idle/walk de data/unit_anim.tsv = `idle_caster` / `walk_caster`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 1] Anel de pregos em pé na coroa do capuz 1,5x e em osso claro (ícone)  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): coroa: anel de 8 pregos de osso claro em pé, 1,5x (0,46 m de altura, 0,16 m de base), em volta do alto do capuz; 2a pista: foice de aço claro grande no alto e à frente; cor de topo: manto âmbar-laranja
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): bata verde-jade 0x3F7058 (primário; era verde-grama) / manto âmbar 0xD88A26 e capuz ferrugem 0xA85E24 (cor de topo, não repete as irmãs) / osso claro 0xF0E4C4 na coroa e máscara; acento: debrum ouro 0xF0C040 e barba turquesa; foice aço claro 0xC4C9D2; botas marrom-escuras
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): caster: cajado grosso (0,20 m) inclinado à frente na mão direita, pé do cajado atrás do corpo, foice no plano do perfil no alto à frente; braço esquerdo livre; tronco ereto
- Locomoção visível (pernas, rodas, asas): botas à vista sob a bata (bata macia acompanha as coxas)
