# BRIEF builder_mech: Mech Robot Builder (Mech)

## Na partida
- Altura: 1.50 u = ~33 pixels de jogo (~45 px a 720p). `UNIT_HEIGHT=1.5` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~6% da altura dele (num bípede de 2,7 m: 0.16 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `biped`; ataque `tool_hammer`; nota: wrench clang
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)

Não fazer (cortado na revisão):
- Lentes redondas dos óculos 1,3x em creme (ícone) sobre a faixa amarela; orelhas mantidas (cortar: detalhe com menos de 2 px de jogo (~0,09 u) na câmera de partida)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): martelo dourado grande na mão direita, atravessado à frente do peito, cabeça do martelo no alto; orelhas pontudas largas e faixa dourada dos óculos na cabeça
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): cinza-ardósia (corpo, cabeça) / castanho (luvas, botas, cinto) / dourado (martelo, óculos, fivela); topo claro = faixa dourada dos óculos e antena amarela no ombro; pés castanho-escuro; acento = amarelo vivo da antena e dourado do martelo
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): braço direito dobrado à frente segura o martelo atravessado diante do peito, cabeça do martelo no alto; mão esquerda livre ao lado; tronco ereto
- Locomoção visível (pernas, rodas, asas): duas pernas curtas com botas
