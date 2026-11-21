# TASK n02A

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n02A.py`, a sheet atual (`artifacts/model-sheets/hand/n02A/sheet.png` do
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
| 1 | cor: esmeralda claro no dorso, garganta e ventre creme-dourado mais largos, membranas verde-menta, baba lima em gota gorda (0,15) pendendo do bico em gancho; cabeça e pescoço mais grossos, dedos das asas 0,07 a 0,11, escamas do dorso maiores, garras finas removidas; asas abertas para fora. off disc 0,11; gate breath PASS; 996 tris, 63 peças | não enviado (de frente, na câmera de partida, as asas ainda ficavam de quina: 3f) |
| 2 | asas: bordo de ataque sobe para fora e a corda vai para trás (membrana virada para cima e para a câmera). off disc 0,11; gate breath PASS; 996 tris, 63 peças; mesh_lint 0/0/0; C901 ok | PASS 7/8 (R4: membranas quase brancas em área grande, patas sem escuro; corpo esmeralda um pouco fraco na grama); aprovada, fica esta |
| 3 | p3b (1 build, só defeito R4): membranas menta menos brancas (AEEFB4 -> 84DCA0), canelas em verde-escuro (pés escuros); forma igual; off disc 0.11; gate breath PASS (0.53 H); mesh_lint 0/0/0; 996 tris | sem revisor nesta rodada (julgado pelo builder em review.png e clips.png) |
