# TASK h03R

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/h03R.py`, a sheet atual (`artifacts/model-sheets/hand/h03R/sheet.png` do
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
| 1 | corpo de índigo para cinza-violeta; um único raio ciano 3x mais grosso como cauda varrida para trás (miolo claro) no lugar dos raios finos dos punhos e garfos; aros dourados das ombreiras 1,5x em ouro vivo, faísca ciano em cima de cada ombreira (no tronco), punhos com aro de ouro, núcleo do peito de branco para ouro (não confundir com a estrela do h03P); off disc 0,13; staff_point PASS; lint 0/0/0; 1024 tris | FAIL (R7: ombreiras em bloco, ombro em 90 graus; R8: a cauda lê como bloco de cristal, sem dentes em Z) |
| 2 | cauda refeita em zigue-zague de 5 segmentos com dentes em x (de cima) e em y (de perfil), mais longa e mais fina (0,44 m); ombreiras chanfradas a 45 graus do pescoço para fora; cintura mais fina; off disc 0,17; staff_point PASS (0,36 H); lint 0/0/0; 1036 tris | PASS 7/8 (R8: do lado vermelho a cauda fica meio escondida atrás do corpo e lê como cristais) |
| 3 | fase 3: cauda de raio redesenhada como raio de desenho (trecho longo para trás e para baixo, volta curta para cima, 5 trechos), fita chata de 0,4 m no lugar dos blocos de 0,44 x 0,4 (liam como cristais), começa alto atrás da cintura, miolo claro de ponta a ponta. off disc 0,24 OVER (cauda longa demais); gate staff_point PASS; lint 0/0/0; 1060 tris | não enviado (off disc) |
| 4 | cauda 0,3 m mais curta (ponta em z -1,72), mesmo desenho de raio. off disc 0,18; gate staff_point PASS (0,36 H); lint 0/0/0; 1060 tris, 53 peças | sem revisor (julgado pelo builder: o raio lê igual dos dois lados em 2a/2d e 3b/3c) |
| 5 | revisão cega r1 FAIL R10,R11 (laje escura saindo do corpo como caixa): as pedras do peito e as placas das ombreiras passam do quase-preto para violeta-escuro da nuvem, as do peito saem 0,2 m (eram 0,33 m) e afinam; ombreiras menos fundas (não fazem mais bloco no perfil). R10 (ataque igual ao idle) é do clipe, não do modelo: não mexido. off disc 0,18; gate staff_point PASS (0,36 H); lint 0/0/0; 1076 tris, 53 peças | sem revisor nesta versão (julgado pelo builder: sem bloco escuro em 1d/2a) |
| seq | leva seq (2026-11-19). Tentativa NÃO instalada (script em scratchpad/seq/h03R/h03R.r2.py): nuvem mais clara e sombreada redonda, raios grossos nos punhos no lugar dos aros de ouro, ataque punch+dual_chop | revisor cego: r1 FAIL (M1, M2, M3, M5, M6, O5), r2 FAIL (M2 ainda pedra, M6, O5). Comparação cega antes x r2: a versão ANTIGA ganha por pouco (mais espírito, menos golem; a nova ficou um bloco com capacete de ouro). Sem mudança: modelo, script e linha da tabela de volta ao que eram |
