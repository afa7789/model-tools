# BRIEF h03P: Elemental Of Lightning (Elemental)

## Na partida
- Altura: 1.10 u = ~24 pixels de jogo (~33 px a 720p). `UNIT_HEIGHT=1.1` no hand_review.sh.
- Peça com menos de 0.09 u some: no modelo isso é ~8% da altura dele (num bípede de 2,7 m: 0.22 m). Arma e peça de identidade: 3 pixels de jogo ou mais.
- Vista na revisão: G (P = identificada na partida, G = não separa das irmãs, S = só sheet).
- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.

## Rig e papel
- Família: `wraith`; ataque `cast_shoot`; nota: floating bolt flinger; static shock; topples in death
- Papel: nenhum (idle e walk atuais da família).

## Mudanças pedidas (revisão final)
- [M, impacto 3] Estrela de oito pontas no peito 2,5x em ciano-branco vivo, repetida no topo da cabeça (ícone); cabeça-nuvem em cinza-claro sobre corpo ardósia  
  Veredito: manter, sobe: corpo índigo escuro com nuvem branca; nenhum raio/acento visível de cima: estrela no topo confirmada
- [S, impacto 2] Dois raios subidos para os ombros como antenas; os de baixo ficam em um só, grosso  
  Veredito: manter

## Par confundível
| `h03P` ~ `h03R` | iguais (índigo + nuvem branca) | `h03P` estrela ciano-branca no topo; `h03R` raio grosso como cauda e aros dourados |

## A preencher pelo builder antes de modelar
- Peça de identidade (uma, grande, no topo ou à frente): estrela de oito pontas ciano-branca, grande, deitada no topo da cabeça (raio 0,6 m, miolo branco), repetida no peito (2,5x)
- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou vermelho vivo em área grande, nada de preto chapado): corpo ardósia 0x5C6870 / sombras 0x48535B / braços carvão-azulado 0x3D464F; topo: cabeça-nuvem cinza-claro 0xB9BFC7; acento: estrela ciano 0x4FE4FF com miolo branco, raios 0x8FEFFF; ombreira carvão com friso dourado; sem azul de time, sem preto
- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): sem papel (idle/walk da família wraith): braços longos soltos à frente, uma faísca em cada punho; dois raios-antena saem dos ombros para cima e para trás (presos ao tronco); tronco reto
- Locomoção visível (pernas, rodas, asas): espírito flutuante sem pernas: um só raio grosso como cauda embaixo do corpo, varrido para trás
