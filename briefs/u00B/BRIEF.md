# BRIEF u00B: Greater Skeleton Warrior (Invocadas, variantes e perks)

## Na partida
- Altura: 1.10 u = ~24 pixels de jogo (~33 px a 720p). `UNIT_HEIGHT=1.1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~8% da altura dele (num bípede de 2,7 m: 0.22 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: S (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `chop_2h+slice_2h`; nota: two-hand sledgehammer (no sword), helmet and pauldrons
- Papel: **shoulder** -> colunas idle/walk de data/unit_anim.tsv = `idle_shoulder` / `walk_shoulder`. O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços.

## Mudanças pedidas (revisão final)
- [S, impacto 2] Marreta apoiada no ombro apontando para trás; ombreiras e chapéu em aço no lugar do marrom (ícone: capacete amassado e peitoral)  
  Veredito: manter: não verificada na partida (só sheet)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): marreta de duas mãos deitada no ombro direito: cabo grosso de madeira e cabeça larga de ferro escuro atravessada atrás da cabeça, apontando para trás e para cima
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): aço claro no chapéu de aba, nas ombreiras e no peitoral (primário, topo claro), osso creme nos braços e pernas (secundário), ferro escuro da marreta e madeira do cabo (terciário); faixa verde viva em volta do chapéu (acento no alto); sem azul, vermelho ou preto em área grande
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): a mão direita segura o cabo à frente do ombro direito, a marreta deita no ombro e aponta para trás e para cima; o braço esquerdo pende livre e balança ao andar; tronco reto
- Locomoção visível (pernas, rodas, asas): duas pernas de osso
