# TASK e001

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/e001.py`, a sheet atual (`artifacts/model-sheets/hand/e001/sheet.png` do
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
| 1 | capuz em pico até 3,12 m cinza-claro, arco 2x cor de osso, capa ameixa | PASS (R6 falhou: lanterna lilás baixa, 1-2 px) |
| 2 | p3b: elfa esguia (pernas longas, cintura fina, braços finos com cotoveleira), punho fechado na empunhadura do arco e na argola da lanterna (lanterna facetada com corrente), capuz em gota com aba, peitilho, cintas, bolsa, capa com dobras e pontas, botas com bico; ossos dos braços e arco intocados (palavra do hand_grip.tsv); off disc 0,04; bow PASS (0,69 H); lint 0/0/0; 1688 tris | auto-revisão do builder (sheet, review linhas 2-4, clips); sem revisor cego |
| seq | leva seq (2026-11-19). Ler na partida: caçadora encapuzada com arco recurvo claro atravessado à frente e lanterna violeta. Falha: o arco sumia atrás do corpo num quadro do ataque. Mudança: o braço de cima do arco sai para fora e para a frente, pontas grossas (0,07), fio grosso. Largura do braço: mantida (fina). bow PASS (0,69 H); lint 0/0/0; tris 1688; pegada 0,279 -> 0,318 | revisor cego: PASS (só O5). Ressalva: nos quadros parados em jogo o arco ainda quase não aparece (só nos quadros do tiro) |
