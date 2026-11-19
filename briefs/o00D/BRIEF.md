# BRIEF o00D: Elemental Of Wind (Elemental)

## Na partida
- Altura: 1.10 u = ~24 pixels de jogo (~33 px a 720p). `UNIT_HEIGHT=1.1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~8% da altura dele (num bípede de 2,7 m: 0.22 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `shard`; ataque `keyed_pulse`; nota: per table; gale
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [M, impacto 3] Núcleo laranja 2x na junção do V, virado para a frente, e duas fitas de vento teal saindo para trás (ícone de Gale)  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): núcleo laranja grande (2x), facetado, virado para a frente na junção do V, e duas fitas de vento teal grossas saindo para trás (ícone de Gale)
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): nuvem teal-pálido 0xC4DDD9 / sombra 0x9DBDBA; lajes do V cinza-escuro 0x5B5C63 e 0x46474E; acento: núcleo laranja 0xFF8A1E com ponta clara e fitas teal 0x21B3A4 / 0x178C86 no alto; sem azul nem vermelho de time, sem preto
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem papel e sem braços (família shard, idle = walk = voo): nuvem no vão das duas lajes em V, núcleo à frente, fitas para trás presas ao corpo
- Locomoção visível (pernas, rodas, asas): flutua: as duas lajes batem de leve como asas (20% do bater da família, para o V não se desfazer andando); as fitas de vento para trás dizem a direção
