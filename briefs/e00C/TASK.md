# TASK e00C

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/e00C.py`, a sheet atual (`artifacts/model-sheets/hand/e00C/sheet.png` do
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
| 1 | pose fwd (dois braços dobrados à frente, bola de seiva verde na mão direita), galhada 1,3x mais aberta e grossa em osso-creme com uma lanterna verde 2,5x em cada ponta de fora (pendem para baixo: o topo da caixa não subiu), máscara de crânio creme, verde tirado das canelas e dos pés; off disc 0,14; tris 960 | sem revisão (braços baixos: lia como sentado) |
| 2 | braços nivelados à altura do peito, pontas da galhada e lanternas recuadas para ler de perfil; altura 3,21 (antes ~3,19); off disc 0,12; attack_gate throw PASS; mesh_lint 0/0/0; tris 960 | PASS (R8 FAIL: lê como bruto corpo a corpo, a bola de seiva some em 3b; máscara de crânio não se lê de perfil) |
| 3 | p3b (1 build): braços 0,33 -> 0,28 afinando a 0,21 (eram largos como o tronco), nó no cotovelo, cotovelo junto ao corpo, punho de madeira fechado à esquerda e mão aberta sob a bola de seiva à direita; caixas de musgo das costas -> manto em leque, cinta de musgo, sulcos da casca, órbitas em cunha; pernas: coxa em cunha, canela que abre em raiz, nó de musgo no joelho, quatro raízes abertas por pé (era uma laje); galhada creme com lanternas verdes e paleta iguais; off disc 0.12; gate throw PASS (0.99 H); mesh_lint 0/0/0; 1596 tris | sem revisor nesta rodada (julgado pelo builder em review.png e clips.png) |
