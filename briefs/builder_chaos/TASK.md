# TASK builder_chaos

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/builder_chaos.py`, a sheet atual (`artifacts/model-sheets/hand/builder_chaos/sheet.png` do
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
| 1 | chifres 1,5x em osso-creme (para fora e para trás, sem ganhar altura), gola anelada de osso, pele vermelho de time -> brasa laranja-queimado, preto -> carvão-vinho, avental e elmo um tom acima; ferramenta engrossada (cabo de madeira 0,17 m, roda de válvula em latão amarelo = acento, ancinho de 3 dentes grossos em aço claro), olhos e cruz amarelos; off disc 0,03; tool_pickaxe PASS (2,27 H), tool_chop PASS (2,11 H) (já passavam no HEAD); 1096 tris; lint 0/0/0; altura 2,61 m (HEAD 2,62) | PASS 8/8 (fraco: pernas brasa perdem contraste no disco vermelho em 3c) |
| 2 | p3c: braços 0,8x (eram quase o tronco), mão esquerda aberta com polegar, punho direito fechado no cabo. off disc 0,03; tool_pickaxe+tool_chop PASS; tris 1160 | revisor cego p3: 1a FAIL (R5, R9 braço grosso) -> braços mais 0,84x; 2a FAIL (R3 cabo fino, R10 mãos no cabo; a foto de jogo saiu sem a unidade: construtor não aparece no treino). NÃO aprovada |
| 3 | p3c perna 2: cabo da ferramenta 0,125 (era 0,085). gates PASS; tris 1160 | 3a (com foto de jogo do construtor): PASS 10/10 |
