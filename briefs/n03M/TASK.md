# TASK n03M

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n03M.py`, a sheet atual (`artifacts/model-sheets/hand/n03M/sheet.png` do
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
| 1 | chapéu de palha -> laqueado jade claro com botão dourado (anel de contas jade mantido sob a aba); papel caster: glaive grossa inclinada à frente na mão direita, lâmina de jade larga 1,3x à frente do chapéu; preto -> carvão; off disc 0,09; attack_gate PASS nos dois | PASS 8/8 (ressalvas: túnica ardósia perto do azul em 3b; lâmina mais fina em 3c) |
| 2 | p3c perna 2 (polimento): mangas mais finas em cunha, punho fechado na haste, mão esquerda com polegar. gates PASS; off disc 0,09; tris 1228 | PASS 10/10 |
| 3 | arma por dentro do corpo (usuário viu na sheet; varredura geométrica confirmou): o cabo da glaive atravessava o barril do quadril; só posição: o pé da glaive vai para a frente do barril e o cabo sobe por fora do tronco, mão direita nele, mesma altura e comprimento; off disc 0,08; gate staff_point PASS (0,98), cast_shoot PASS (0,52); tris 1228 | auto: glaive à vista de ponta a ponta |
