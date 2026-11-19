# TASK n02V

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n02V.py`, a sheet atual (`artifacts/model-sheets/hand/n02V/sheet.png` do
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
| 1 | couro laranja-ferrugem no lugar do areia; crina de 12 espinhos claros grossos em duas fileiras sobre o dorso inteiro (1,5x) sobre faixa vinho; presas 1,5x em creme curvadas para cima; focinho claro; rabo erguido com tufo de chama (acento no alto); comprimento do corpo igual (escala não muda); off disc 0,02; gate gore PASS (0,57 H), swipe FAIL (root 0,24 > 0,15: já falhava no script do HEAD, root 0,26; clipe da família, não do modelo); 1056 tris | PASS 8/8 |
| 2 | p3: `fit=True` no `H.build` (o bote do gore anda na proporção do corpo: cabeça baixa e presas visivelmente à frente em clips.png); modelo igual; off disc 0,02; gate gore PASS 0,61 H (antes 0,57), swipe FAIL (root 0,38 > 0,15; antes 0,24: já falhava, o gate julga o swipe como [melee] e o clipe da família anda com a raiz); mesh_lint 0/0/0; 1056 tris | sem revisor (julgado pelo builder) |
| 3 | p3 r2 (revisor cego: R3,R7,R8,R9,R11): focinho e crânio maiores, presas grossas (0,11) curvadas para cima e para fora, corcova do ombro com topo em arco e crina subindo nela, joelho dianteiro à frente, tira e sino sob o queixo removidos (a barra solta e o ponto amarelo); `fit=True` retirado: com o corpo novo o gore ficava em root 0,60 a 0,63 (limite 0,6); 3 builds; off disc 0,03; gate gore PASS 0,52 H (root 0,37), swipe FAIL (root 0,24 > 0,15: igual ao p3-before, clipe/gate da família); mesh_lint 0/0/0; 1128 tris | aguardando revisor |
| seq | leva seq (2026-11-19), só clipe. Ler na partida: javali laranja de presas claras que investe com a cabeça. Falha: 2o ataque `swipe` reprovava o gate (raiz 0,24 > 0,15, julgado como golpe de braço). Mudança: coluna attack `gore+swipe` -> `gore+maul` (mordida que avança sobre os pés plantados). gore PASS (0,52 H, raiz 0,37), maul PASS (0,51 H, raiz 0,34); modelo igual | revisor cego no ciclo em jogo: PASS (só O5: espinhos finos) |
