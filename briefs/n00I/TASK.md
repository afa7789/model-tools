# TASK n00I

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n00I.py`, a sheet atual (`artifacts/model-sheets/hand/n00I/sheet.png` do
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
| 1 | pose shoulder nas juntas: cotovelo direito dobrado, punho à frente do ombro, malho deitado no ombro direito apontando para trás, para cima e para o meio (cabeça de pedra atrás do crânio, lê dos dois lados); cabo 0,09 e cabeça de pedra 0,27 x 0,54 (era 0,2 x 0,42); paleta intacta; `hand="R:-0.67,-1.68,0.84"` no build; junta `forearm.R` na pegada nova. off disc 0,04; gate chop PASS (2,10 H, line 0,93); lint 0/0/0; 1104 tris | PASS 7/8 (R8 leve: cabo não lê na linha 3 e a pedra cinza mistura na 3c; sugestão opcional de clarear a pedra, não aplicada: cor fora do escopo) |
| nota | altura da caixa de descanso 2,392 m (instalado) -> 2,656 m (cabeça do malho atrás do crânio; o instalador recalcula scale). Cabeça do malho ficou ~1,35x apesar de o brief cortar o 1,3x: era o mínimo para 3 px na linha 3. clips.png: chop sai do ombro e desce à frente sem atravessar o crânio. Sem peça dieselpunk nova (escopo: só a arma no ombro). Ícone (unit/n00I.png): sapo teal de boca aberta, já não batia com o lima; nada mudou | |
| 2 | p3b (acabamento): braços finos de murloc (ombro 0,26 -> 0,17, cotovelo 0,115, punho 0,09; eram quase meio tronco) em cunhas com cotovelo marcado; mão esquerda grande palmada aberta (P.mitten + dedos teal), direita em punho grande fechado NO cabo (P.fist); malho com faces chanfradas; pesos de pedra do cinto em cunha e presos à corda (as caixas pendiam abaixo do quadril). Pose shoulder, paleta e cabeça iguais. off disc 0,03; gate chop PASS (2,09 H); mesh_lint 0/0/0; 1384 tris | sem revisor nesta rodada (coordenador) |
