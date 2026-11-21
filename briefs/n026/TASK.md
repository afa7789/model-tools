# TASK n026

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n026.py`, a sheet atual (`artifacts/model-sheets/hand/n026/sheet.png` do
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
| 1 | pose caster: cajado-totem (raio 0,10, bloco com rosto claro) inclinado à frente na mão direita com folhas douradas na ponta, à frente da aba; chapéu cônico de palha clara com aba e faixa escuras; preto trocado por vinho e ameixa; garras grossas; `hand="R"` no build (a tabela dizia mãos nuas); off disc 0,15; attack_gate cast_shoot PASS; mesh_lint 0/0/0; tris 956 | PASS (R1 a R8) |
| 2 | p3b (1 build): o mesmo acabamento do n028: postura ereta (quadril z -0,06, cabeça 0,2 m para trás, focinho ainda sai da aba), braços médios (0,24 -> 0,20/0,16) com cotovelo, pata fechada no cajado, pata esquerda aberta com garras, cabeça com crânio redondo, sobrancelhas e tufos de bochecha, peito mais claro, bolsa de ervas, pernas em cunha, patas com garras; chapéu de palha, totem de folhas douradas e paleta iguais; off disc 0.16; gate cast_shoot PASS (0.70 H); mesh_lint 0/0/0; 1572 tris | sem revisor nesta rodada (julgado pelo builder em review.png e clips.png) |
| seq | leva seq (2026-11-19). Ler na partida: xamã furbolg de chapéu de palha com cajado-totem. Falha: o chapéu cobria o corpo visto de cima. Mudança (chapéu é decisão do usuário, fica): aba 0,92 -> 0,62 e chapéu tombado para trás. Largura do braço: mantida. cast_shoot PASS; lint 0/0/0; pegada igual | revisor cego: PASS (só O5); ombros, braços e cajado aparecem em volta do chapéu |
