# BRIEF hmtm: Mortar (Human)

## Na partida
- Altura: 0.95 u = ~21 pixels de jogo (~28 px a 720p). `UNIT_HEIGHT=0.95` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~9% da altura dele (num bípede de 2,7 m: 0.26 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: P (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `vehicle`; ataque `keyed_recoil`; nota: model is a mortar on a wheeled base (unit_anim.tsv said crew): fires with a recoil
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [S, impacto 2] Segundo tripulante (rosa-pêssego com cones laranja) repintado no cáqui da raça  
  Veredito: manter: tripulante rosa-pêssego confirmado (é o ponto mais claro da cena e não parece Human)
- [S, impacto 2] Ogiva vermelha do projétil 1,3x, erguida acima da boca do morteiro  
  Veredito: manter: peça na horizontal lê; na vertical some (regra C)

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): tubo curto e grosso do morteiro com aros dourados, inclinado para a frente, e o projétil de ogiva vermelha (1,3x) erguido deitado acima do tubo (sobre o eixo dele, atrás da boca) pelo tripulante
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): cinza-ferro (tubo e carro) / cáqui-oliva da raça (os dois tripulantes; o grande deixou de ser rosa-pêssego com laranja) / ouro velho (aros); topo claro = capacetes de aço claro dos tripulantes; acento saturado no alto = ogiva vermelho-alaranjada; furo do tubo em carvão (sem preto); calça do segundo tripulante fora do azul
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): máquina: tubo aponta para a frente e para cima; tripulante grande atrás do tubo ergue o projétil deitado (ogiva à frente) acima do tubo; tripulante menor ao lado com o martelo em pé. Sem clipe de papel (vehicle)
- Locomoção visível (pernas, rodas, asas): quatro rodas de ferro com cubo dourado, visíveis nos dois lados
