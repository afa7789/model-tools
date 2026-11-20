# TASK u00D

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/u00D.py`, a sheet atual (`artifacts/model-sheets/hand/u00D/sheet.png` do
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
| 1 | casaco marrom -> branco-osso/cinza-gelo, ombros quadrados 1,3x com cristais verdes, cúpula verde-gelo 1,5x, cajado grosso inclinado à frente (caster), sem fiapos nos pés; off disc 0,09; attack_gate PASS (staff_point, cast_shoot); 1240 tris | PASS 8/8 (obs.: caveira só de perto; livro baixo) |
| 2 | p3: ombreiras 1,3x de caixa para cunha de 6 lados (manto que cai para fora e fecha em cima, debrum cinza-gelo; cristais iguais), braços finos de conjurador (0,20 -> 0,17/0,13 no cotovelo) com manga em sino, mão em luva + polegar sobre o cabo, caveira 0,04 à frente e mais larga com olhos verdes em cunha maiores, livro erguido à frente do quadril (cotovelo/mão esquerdos novos, livro em pé com capa, lombada e polegar), cajado em troncos afunilados; off disc 0,09; staff_point 0,52 PASS (igual), cast_shoot strike 0,56, move 0,49 (antes 0,59) | autoavaliação: livro lê melhor; move do cast_shoot caiu |
| 3 | p3: mão do livro mais longe do cotovelo (0,57 1,32 0,46) para devolver curso ao cast_shoot; caixa 3,14 x 1,70 (igual); off disc 0,09; staff_point 0,52 PASS (igual); cast_shoot strike 0,62 PASS (antes 0,56), move 0,53 (antes 0,59; limite 0,10); gap 0,020/0,012 (antes 0,026/0,015); 1384 tris; mesh_lint 0/0/0 | autoavaliação: R1-R8 PASS; livro creme agora aparece do lado vermelho (3c/3e), olhos verdes em 3f; caveira continua pequena na linha 3 (fica sob a cúpula, que é a identidade) |

## Leva sequencial (2026-11-20)
Como instalado: revisores em jogo 1 PASS (só O6: livro baixo no joelho) e 1 FAIL (M3 haste com ~2 px; M5 braços finos, livro invisível; O5). r1: haste 1,5x em latão claro própria (0xC2A462), braços 1,2x, livro maior com capa teal mais clara e subido à altura do quadril. Revisor: FAIL só M4 (cúpula grande demais: é a peça de identidade 1,5x da revisão final, não encolhida) + O5. Comparação cega antes x r1: r1 (haste contínua e grossa, mão do livro mais clara; margem pequena). Fica r1. Pegada 0,207 -> 0,212.
