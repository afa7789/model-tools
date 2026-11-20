# TASK u001

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/u001.py`, a sheet atual (`artifacts/model-sheets/hand/u001/sheet.png` do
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
| 1 | braços abertos para os lados (joints nos cotovelos/pulsos reais), sem mudança de cor nem olhos novos; off disc 0,03; keyed_pulse PASS; 788 tris | PASS 8/8 (R4 no limite: base clara no perfil) |
| 2 | p3: valor em degraus: chapéu (aba e copa) em teal claro no topo, barra do vestido em teal escuro e a ponta em teal profundo até a gota roxa, a base afina em ponta (0,19 -> 0,12: sem pedestal); braços finos de fantasma em cunha (0,15-0,18 -> 0,13-0,11) com a manga abrindo no punho e luva menor, os dois iguais; juntas, garras e olhos iguais (nenhum olho novo); off disc 0,03; attack_gate keyed_pulse 0,62 -> 0,62 PASS; 740 tris; lint 0/0/0; caixa 2,64 x 0,96 -> 2,64 x 0,96 | auto: R1-R8 PASS (R6 fraco como antes: o único acento é a gota roxa embaixo; olhos não foram aumentados por regra) |

## Leva sequencial (2026-11-20)
Como instalado: revisores em jogo 1 PASS (só O1) e 1 FAIL (M3: luvas-garra com ~2 px; O3: o único roxo é a gota embaixo; O5). r1: fita do chapéu roxa (acento no alto; era marinho), manga, luva e mão 1,3x mais grossas com a mão em cinza-violeta escuro, garras 1,4x. Revisor: PASS (só O5, fita e bordas da luva com 1-2 px). Pegada 0,351 -> 0,352.
