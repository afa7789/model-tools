# TASK e00E

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/e00E.py`, a sheet atual (`artifacts/model-sheets/hand/e00E/sheet.png` do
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
| 1 | preto -> vinho; pernas 1,15x com tronco mais curto e ombros mais estreitos (altura igual, TOP 2,72); manto curto em sino; cabeça abaixada 0,16 m para caber o nimbo âmbar (peça de topo) sem subir a caixa; livro creme 1,5x no centro do peito, as duas mãos por baixo (sai o braço solto). off disc 0,00; `chop` PASS (0,75 H), `cast_shoot` PASS (0,61 H); 1008 tris; lint 0/0/0 | FAIL: R3 e R8 (de perfil o livro é uma lasca creme de ~2 px colada ao tronco) |
| 2 | livro gordo (0,24 -> 0,42 m), adiantado e deitado 30 graus, folhas creme dos dois lados, lombada vinho embaixo, fecho âmbar na capa; punhos adiantados. off disc 0,06; `chop` PASS (0,92 H), `cast_shoot` PASS (0,66 H) (no HEAD: 1,07 e 0,62, PASS); 1020 tris; lint 0/0/0 | PASS 8/8 (ressalva: a 720p o corpo fino lê como bloco compacto) |

Nota: o GLB tem UMA figura (o Smiley), como no HEAD e na nota de `data/unit_anim.tsv` ("one figure per GLB; the sim spawns two units"); a Weeper é o `n02K`. `n02L` usa este mesmo GLB, então a invocada também mostra o nimbo da lendária.

Altura medida (mesh_lint pivot.height): 2,756 m contra 2,847 m do HEAD (não cresceu). `clips.png` conferido: no `chop` o livro sobe acima da cabeça e desce à frente; no `cast_shoot` a mão direita solta o livro e conjura. A caixa de descanso ficou mais funda (livro à frente, nimbo atrás): conferir a pegada de colisão na instalação.
| 3 | p3c perna 2: papel fwd (ereto), livro 1,2x com capa mais clara F4E8C8. gates PASS; off disc 0,07; tris 1020 | 3a: PASS 10/10; n02L (mesmo GLB) com foto de jogo: PASS 9/10 (R7) |
