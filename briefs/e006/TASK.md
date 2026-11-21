# TASK e006

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/e006.py`, a sheet atual (`artifacts/model-sheets/hand/e006/sheet.png` do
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
| 1 | cor: corça castanho-fulva com 7 pintas creme grandes (0,14) na garupa, cabeleira verde-primavera longa até a garupa (presa ao tronco), ponta-folha 1,5x em ouro vivo, luvas carvão; patas, braços, rabo e haste engrossados; lança inclinada 52 graus para a frente. off disc 0,06; gate throw PASS; 1272 tris, 66 peças | não enviado (no walk a lança virava de ponta para baixo: o idle e o walk da família giram o antebraço de modos diferentes) |
| 2 | lança de pé como na prancha. off disc 0,22 OVER; gate throw PASS | não enviado (nos clipes a ponta ia para trás, junto à cabeça, e o cabo para a frente) |
| 3 | lança posta no eixo em torno do qual o antebraço gira entre o idle e o walk (medido no GLB: 56 graus): fica nivelada à frente nos dois clipes, ponta dourada adiante, cabo longo para trás (equilibra o disco); `hand="R:-0.04,0.72,-0.69"` (a medida lia o cabo longo como lâmina e a lança era arremessada de costas). off disc 0,13; gate throw PASS; 1272 tris, 66 peças; mesh_lint 0/0/0; C901 ok | PASS 8/8 (ressalvas: cabo com ~2 px, pintas pequenas); aprovada, fica esta |
| 4 | p3b (1 build): braços finos de dríade em P.limb, punho fechado na lança (P.fist no grip) e mão esquerda aberta (P.mitten), olhos em cunha, cinto dourado e saiote de folhas na junção com a corça, patas de cervo em cunha com jarrete e canela fina, casco menor; lança, cabeleira e paleta iguais; off disc 0.13; gate throw PASS (1.37 H); mesh_lint 0/0/0; 1840 tris | sem revisor nesta rodada (julgado pelo builder em review.png e clips.png) |
