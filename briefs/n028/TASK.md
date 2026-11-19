# TASK n028

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n028.py`, a sheet atual (`artifacts/model-sheets/hand/n028/sheet.png` do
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
| 1 | sem chapéu nem capuz nem manto de folha; laranja-âmbar (clareado para sair do disco vermelho) com listras ameixa em anéis no dorso, ombros e crânio; colar de pelo creme denteado; pose caster com cajado-totem 1,5x de rosto claro e penas turquesa; `hand="R"` no build; off disc 0,08; attack_gate cast_shoot PASS; mesh_lint 0/0/0; tris 1148 | PASS (R8 FAIL leve: rosto do totem encosta no peito creme em 3c; cauda não aparece na linha 3) |
| 2 | p3b (1 build): postura ereta (quadril de z -0,2 para -0,06, cabeça 0,27 m para trás: lia como mergulho), braços médios peludos (0,24 -> 0,20 afinando a 0,16) em P.limb com cotovelo, cotovelo do cajado junto ao corpo e pata fechada no cajado (P.fist), pata esquerda aberta com três garras; cabeça de urso (crânio redondo, nariz em cunha, sobrancelhas, orelhas com miolo), colar de presas, bolsa de ervas, coxas/canelas em cunha com joelho, patas de urso com três garras; totem, listras e paleta iguais; off disc 0.08; gate cast_shoot PASS (0.75 H); mesh_lint 0/0/0; 1780 tris | sem revisor nesta rodada (julgado pelo builder em review.png e clips.png) |
