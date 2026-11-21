# BRIEF h06R: Gyrocopter (Mech)

## Na partida
- Altura: 0.76 u = ~17 pixels de jogo (~23 px a 720p). `UNIT_HEIGHT=0.76` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~12% da altura dele (num bípede de 2,7 m: 0.32 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `aircraft`; ataque `keyed_strafe`; nota: per table; twin gun dive
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)

Não fazer (cortado na revisão):
- Rotor com pás 1,2x mais largas (somem no contorno do shader de perfil) (sem mudança: o X amarelo do rotor é o que mais lê no Mech; cortar "pás 1,2x")

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): rotor amarelo em X no topo, maior que o corpo; à frente, duas metralhadoras no nariz
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): bege-areia (fuselagem) / verde-oliva (asas) / madeira castanha (bóias); topo claro = rotor amarelo-ouro; nacelas em carvão; acento = amarelo do rotor, vermelho na ponta do leme e na boca de tubarão das bóias
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): aeronave: nariz e as duas metralhadoras apontam para a frente; piloto anão na cabine
- Locomoção visível (pernas, rodas, asas): rotor em X no topo, asas curtas com nacelas de ventoinha, cauda com leme, bóias embaixo
