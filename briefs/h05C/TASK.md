# TASK h05C

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/h05C.py`, a sheet atual (`artifacts/model-sheets/hand/h05C/sheet.png` do
      checkout antigo) e preencher "A preencher" do brief.
- [x] 1. SILHUETA primeiro: pose do papel, peça de identidade, arma na horizontal, anti-caixa (ombro > cintura > quadril,
      cunhas e chanfros, cabeça nunca caixa ou cilindro puro, pernas um pouco mais longas, ombro sem 90 graus).
      Julgar só a linha 1 do review.png (preto no branco: frente, lado, câmera de partida).
- [x] 2. COR: slots da paleta (64x64, uma cor por peça, sem contorno preto), topo claro, acento saturado no alto,
      corpo fora do azul/vermelho de time. Julgar as linhas 2 e 3.
- [x] 3. ESCALA DE PARTIDA: linhas 3 e 4 do review.png. O que não aparece ali sai ou engrossa.
- [x] 4. Clipes: `clips.png` (idle, walk, ataque), `attack_gate.py`, `mesh_lint.py`.
- [x] 5. REVISOR CEGO: aprova ou lista correções (prompt em docs/MODEL-IMPROVE-METHOD.md). Repetir de 1 a 4 até passar
      ou até a 5a iteração.
- [x] 6. Relatar: iterações, veredito do revisor, norm/escala, tris, o que ficou de fora e por quê.

## Registro
| iteração | o que mudou | revisor |
|---|---|---|
| 1 | pose fwd: fuzil 4,26 m (1,5x) nivelado no antebraço direito, coronha recuada atrás do corpo, cano grosso em aço claro com boca escura, luneta âmbar grande com anéis de latão à frente do capacete, capacete e ombros um tom acima; hand= próprio | PASS (só R8 falha: lê lança-foguete, luneta parece coaxial ao cano e coronha na altura do ombro; R3 e R7 marginais) |
| 2 (disco) | correção de disco: fuzil encurtado de 4,26 para 3,06 m e equilibrado em volta do corpo (coronha em cunha mais grossa que o cano, cano afinado para 0,26-0,28 m, boca menor, luneta menor, levantada 0,52 m e levada para a frente do capacete); off disc 0,31 -> 0,14 u; 0,8 x profundidade 2,50 <= 2,55 (era 3,40); attack_gate shoot_2h PASS; hand= calculado do pulso à boca | PASS 8/8 (R3, R5, R8 apertados; ressalvas: ainda lê bazuca, luneta tão grossa quanto a arma, cano 1-2 px some na pedra, lanterna amarela do cinto compete com o acento) |
