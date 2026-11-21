# TASK builder_mech

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/builder_mech.py`, a sheet atual (`artifacts/model-sheets/hand/builder_mech/sheet.png` do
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
| 1 | sem mudança de malha (nenhuma pedida); off disc 0,04; gate tool_hammer PASS; 780 tris | FAIL (R2, R3, R8): martelo colado ao flanco, some de um lado |
| 2 | braço direito dobrado à frente, martelo atravessado diante do peito com cabeça 1,5x e cabo grosso; antena amarela mais alta; off disc 0,14; gate tool_hammer PASS (0,79 H; a 1a tentativa com cabo curto deu 0,65 e foi alongada); clips.png: idle e walk limpos, no ataque o martelo passa rente à cabeça; 760 tris | PASS 8/8 (ressalva: antena só de um lado) |
| 3 | p3c perna 2 (polimento): braços em cunha, antebraço esquerdo de verdade, luva aberta com polegar, punho no cabo do martelo, topo da cabeça mais claro. tool_hammer PASS; tris 944 | 7/10 FAIL (R4 corpo num valor só, R7, R10). NÃO aprovada |

## Leva sequencial (2026-11-20)
Precisa ler a 33 px: goblin construtor de orelhas largas com martelo dourado grande à frente.
Falha: corpo, cabeça e pernas no mesmo cinza-ardósia escuro (na sombra do castelo vira mancha); tronco reto.
Mudança: cabeça e orelhas em ardósia clara, avental de couro claro no peito, quadril e coxas escuros; ombro largo e cintura fina.
| 4 | leva sequencial: cabeça e orelhas em ardósia clara, avental de couro claro no peito, quadril e coxas escuros, ombro largo e cintura fina. tool_hammer PASS; off disc 0,14; lint 0; pegada 0,351 -> 0,349 | r1 PASS (só O5: faixa dos óculos, cinto e ferramenta miúdos) |
