# TASK u003

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/u003.py`, a sheet atual (`artifacts/model-sheets/hand/u003/sheet.png` do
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
| 1 | pose caster: cajado bifurcado inclinado à frente na mão direita, arco verde entre os dentes acima do capuz (dentes 0,13 m); mochila-tambor maior com dois isoladores creme e faísca verde; capuz um tom acima do manto; pés em osso escuro; sem preto chapado; off disc 0,04; gate staff_point PASS; mesh_lint 0/0/0; 1064 tris | PASS (falha só R8: forquilha não se lê do lado vermelho; R3 no limite, haste ~2 px) |
| 2 | rodada 3 (p3d): conjurador de pé com o cajado bifurcado plantado (a ponteira flutuava a 0,3 m: agora no chão ao lado do pé direito, haste a 7 graus do prumo); punho fechado com polegar no cajado, mão esquerda aberta com polegar; off disc 0,06; gate staff_point PASS; mesh_lint 0/0/0; 1148 tris | sem revisor cego nesta rodada (o coordenador revisa) |
| 3 | revisor cego r1 FAIL (R7, R8, R11): ombreiras em cunha caindo para o braço; crânio maior e mais à frente na boca do capuz com órbitas escuras, osso mais branco; forquilha maior e aberta com chama verde alta; mochila menor, colada às costas e em couro (a cinza lia como laje solta), isoladores e faísca ficam; off disc 0,09; gate staff_point PASS; mesh_lint 0/0/0; 1172 tris | aguarda nova revisão |
