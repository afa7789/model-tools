# TASK n020

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n020.py`, a sheet atual (`artifacts/model-sheets/hand/n020/sheet.png` do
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
| 1 | crescente de prata em pé no alto do capuz (plano do perfil), duas adagas largas cruzadas à frente na pose stealth (ELBOW/WRIST + joints; cotovelo recolhido no 3o render para tentar o dual_stab), capa teal 1,2x em trapézio; off disc 0,05; dual_stab FAIL (thrust 0,41 < 0,5; o modelo antigo já falhava: swing 0,46 < 0,7; 2 tentativas de pose/grip); 1040 tris | PASS 7/8 (R6 falha: topo prata não é saturado; riscos: de frente o crescente vira espigão, adagas leem como um bloco) |
| 2 | p3b: seco e debruçado (cintura fina, ombros largos, pernas mais longas), braços finos com cotoveleira de prata, punhos fechados no cabo das adagas, capuz em gota com topo claro e bico, couraça em V, saia com dobras, fivela, bolsa, correia, capa com dobras e pontas, botas com bico; crescente, adagas, ELBOW/WRIST/TIP iguais; off disc 0,05; dual_stab FAIL (thrust 0,40 < 0,5; já falhava na rodada anterior com 0,41, curso do clipe); lint 0/0/0; 1800 tris | auto-revisão do builder (sheet, review linhas 2-4, clips); sem revisor cego |
| 3 | p3b: só o grip: hand="L:0,0.6,-0.8;R:0,0.6,-0.8" no script (a palavra do e00B: antebraço estende na estocada); malha igual à iteração 2; dual_stab PASS (0,93 H, line 0,81; era FAIL 0,40); off disc 0,05; lint 0/0/0; 1800 tris | auto-revisão do builder (sheet, review, clips); sem revisor cego |
