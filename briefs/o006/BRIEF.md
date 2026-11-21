# BRIEF o006: Defensive Kodo Rider (Orc)

## Na partida
- Altura: 1.43 u = ~31 pixels de jogo (~43 px a 720p). `UNIT_HEIGHT=1.43` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~6% da altura dele (num bípede de 2,7 m: 0.17 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `mounted`; ataque `lance+slice`; nota: rider with round red shield raised and a spear; rhino mount
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [S, impacto 1] Escudo vermelho de vinho com umbo claro (menos vermelho de time) e placas do kodo em aço claro  
  Veredito: manter

## Par confundível
| kodos `o006`/`o008`/`o00B` | iguais (areia) | `o006` escudo vinho com umbo claro; `o008` dois tambores creme; `o00B` barda de aço |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): escudo redondo vinho com umbo creme, erguido pelo cavaleiro à frente e acima da cabeça, deitado (face para a frente e para cima), quase no eixo: lê dos dois lados
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): kodo areia 0xB39A62 / placas de aço claro 0xB6BAC2 / cavaleiro verde 0x5BC13C; escudo vinho 0x6E1E3A com aro 0x4C1830 e umbo creme 0xEFE2BC (era vermelho de time); topo claro: umbo e placas; acento: faixa âmbar 0xF2A21E na cabeça do cavaleiro (era vermelha); ponta da lança aço claro 0xD0D4DA; botas 0x3E3028 (era quase preto)
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): rider (idle_rider/walk_rider seguram os braços): braço esquerdo erguido com o escudo acima e à frente da cabeça; mão direita baixa segura a lança grossa nivelada à frente, ao lado da cabeça do kodo; tronco reto
- Locomoção visível (pernas, rodas, asas): quatro patas grossas do kodo, cauda atrás
