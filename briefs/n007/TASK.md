# TASK n007

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n007.py`, a sheet atual (`artifacts/model-sheets/hand/n007/sheet.png` do
      checkout antigo) e preencher "A preencher" do brief.
- [ ] 1. SILHUETA primeiro: pose do papel, peça de identidade, arma na horizontal, anti-caixa (ombro > cintura > quadril,
      cunhas e chanfros, cabeça nunca caixa ou cilindro puro, pernas um pouco mais longas, ombro sem 90 graus).
      Julgar só a linha 1 do review.png (preto no branco: frente, lado, câmera de partida).
- [ ] 2. COR: slots da paleta (64x64, uma cor por peça, sem contorno preto), topo claro, acento saturado no alto,
      corpo fora do azul/vermelho de time. Julgar as linhas 2 e 3.
- [ ] 3. ESCALA DE PARTIDA: linhas 3 e 4 do review.png. O que não aparece ali sai ou engrossa.
- [ ] 4. Clipes: `clips.png` (idle, walk, ataque), `attack_gate.py`, `mesh_lint.py`.
- [ ] 5. REVISOR CEGO: aprova ou lista correções (prompt em docs/MODEL-IMPROVE-METHOD.md). Repetir de 1 a 4 até passar
      ou até a 5a iteração.
- [ ] 6. Relatar: iterações, veredito do revisor, norm/escala, tris, o que ficou de fora e por quê.

## Registro
| iteração | o que mudou | revisor |
|---|---|---|
| 1 | casco bordô mantido (decisão do usuário); cabeça, pescoço, patas e cauda de vermelho vivo para laranja-queimado claro (outro valor que o disco vermelho); aro creme do casco mais largo e alto, cúpula um pouco menor (pegada do casco igual à antiga); espinhos creme 1,3x e com base 0,26 m (era 0,16), os do centro mais altos; escudo âmbar no topo (acento); olhos, garras e dentes maiores; boca de quase-preto para vinho; off disc 0,08; gate keyed_spit PASS (0,64 H); mesh_lint 0/0/0; 1392 tris | PASS 8/8 (ressalva: cabeça laranja pequena sobre as patas laranja) |

## Leva sequencial (2026-11-20)
Precisa ler a 22 px: tartaruga-dragão larga de casco bordô com espinhos creme e cabeça de mandíbula grande.
Falha: casco bordô quase preto (0x2E0F18) vira buraco chapado, sem forma.
Mudança: só cor, bordô mantido: casco 0x451422 e topo da cúpula um tom acima (0x64203A).
| 2 | leva sequencial: só cor, bordô mantido: casco 0x451422 (era 0x2E0F18, quase preto) e topo da cúpula um tom acima. keyed_spit PASS; lint 0; pegada 0,507 igual | r1 PASS (nenhum item falha; M6 fraco: o cuspe muda pouco a pose) |

## Playtest (2026-11-22)
Falha (usuário): "acima do casco na tartaruga tem uma parte laranja errada". Era o escudo âmbar da iteração 1, um anel em volta do espinho central.
| 3 | placa do topo pintada com o tom do topo da cúpula (`shell_lt`) e tom `ember` fora da paleta; não apagada, porque sem ela o perfil muda de 0 a 30 graus; geometria, clipes, pegada e tris (1392) iguais | sem revisor cego: correção pedida pelo usuário |
