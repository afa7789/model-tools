# TASK n03G

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n03G.py`, a sheet atual (`artifacts/model-sheets/hand/n03G/sheet.png` do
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
| 1 | pose fwd (fuzil-pique em guarda baixa nas duas mãos, baioneta clara grossa à frente), chapéu jade escuro com aba creme e ponteira de latão, cantil no cinto; off disc 0,06; chop_2h PASS, stab_2h FAIL (swing 0,57 < 0,7; 2 ajustes de grip/pose sem efeito; o modelo antigo passava com 1,02); 952 tris | PASS 8/8 (riscos: chapéu lê jade médio, arma lê lâmina curta) |
| 2 | p3c: braços 0,78x (eram caixas da largura do tronco). off disc 0,06; chop_2h PASS; stab_2h FAIL 0,57 < 0,7 igual ao modelo anterior (não regressão); tris 952 | revisor cego p3: 1a FAIL (R3, R8, R10) -> baioneta 10% mais longa; 2a FAIL (R3 lâmina fina, R10; o barril das costas lê como bloco solto). NÃO aprovada |
| 3 | p3c perna 2: baioneta mais larga; fuzil quase nivelado à frente do peito e mais longo. chop_2h PASS; stab_2h FAIL 0,60 < 0,7 (já reprovava antes de p3: 0,57); off disc 0,10; tris 952 | 3a FAIL (R3, R10); 4a 9/10 FAIL R10 (coronha e barril das costas leem como bloco solto, mãos pouco claras na arma). NÃO aprovada (teto de 4) |
| seq | leva seq (2026-11-19). Ler na partida: panda de chapéu jade com fuzil de baioneta longa à frente. Falha: stab_2h reprovava o gate (0,60 < 0,7; da guarda à frente o caminho sai curvo, line 0,51) e a coronha com o barril das costas liam como bloco solto. Mudança: ataque dual_stab+chop_2h (estocada reta 0,69 H, line 0,98, PASS; chop_2h 2,19 H PASS); coronha acaba logo atrás da mão; barril menor, encostado nas costas, com duas alças creme por cima dos ombros. lint 0/0/0; tris 1000; off disc 0,15 | revisor cego no ciclo em jogo: PASS (M1 a M6 e O1 a O6) |
| seq | leva seq (2026-11-19). Só clipe (modelo e largura dos braços iguais): a mão de apoio é resolvida sobre a arma nos golpes de duas mãos (hand_unit._hold: IK de dois ossos no esqueleto da própria unidade, alvo preso ao antebraço da arma). dual_stab PASS, chop_2h PASS; pior desvio 1,25 | comparação cega: igual; não piorou |
