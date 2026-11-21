# TASK n01T

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n01T.py`, a sheet atual (`artifacts/model-sheets/hand/n01T/sheet.png` do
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
| 1 | pose brute (serras à frente dos joelhos), serras 1,5x em aço claro com dentes, deitadas 40 graus para fora; manômetro creme no topo traseiro; grade laranja 1,3x; preto vira carvão; off disc 0,11; gate dual_chop PASS; 1512 tris | PASS 8/8 (ressalva: no perfil só a serra de perto aparece) |
| 2 | p3c perna 2 (polimento): braço em cunha. dual_chop PASS; off disc 0,11; tris 1536 | 8/10 FAIL (R3, R8: de perfil só uma das duas serras lê; a outra fica atrás do corpo). NÃO aprovada |

## Leva sequencial (2026-11-20)
Precisa ler a 31 px: mecha de duas pernas com DUAS serras circulares claras, piloto verde no topo.
Falha: de perfil a serra de longe fica atrás do casco (as duas no mesmo lugar, baixas).
Mudança: r1 serras desencontradas (a de longe ficou de canto, lê garra fina: descartada); r2 as duas erguidas à frente do peito, quase deitadas (65 graus), lado a lado.
| 3 | leva sequencial: r1 serras desencontradas (a de longe de canto: descartada); r2 as duas erguidas à frente do peito, deitadas 65 graus, lado a lado. dual_chop PASS; off disc 0,15; lint 0; tris 1536; pegada 0,440 -> 0,505 (+15%) | r2 PASS (só O1: casco e pernas no mesmo valor) |
