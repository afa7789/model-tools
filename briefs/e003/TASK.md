# TASK e003

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/e003.py`, a sheet atual (`artifacts/model-sheets/hand/e003/sheet.png` do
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
| 1 | rabo de cavalo azul-claro 1,5x grosso nascendo num topete no alto do capuz, fio do arco azul vivo, arco 0,16 m, capa/capuz de quase preto para ameixa-carvão; off disc 0,01; bow PASS; 1068 tris | PASS 8/8 (riscos: flechas brancas da aljava leem como pluma branca da irmã; arco some do lado 3c) |
| 1b | depois do PASS, só paleta: penas das flechas de branco para castanho 0x9A7A52 (não repetir a pluma branca do e004); sem nova revisão; off disc 0,01 | (não revisto) |
| 2 | p3b: elfa esguia (pernas mais longas, tronco curto, cintura fina, braços finos em cunha com cotoveleira), punho fechado no arco e mão aberta, botas com bico, capuz em gota, peitilho, bandoleira, bolsas, capa com dobras e pontas, anel no rabo de cavalo; rabo azul, arco e fio azul iguais; off disc 0,02; bow PASS (0,49 H); lint 0/0/0; 1780 tris | auto-revisão do builder (sheet, review linhas 2-4, clips); sem revisor cego |
| seq | leva seq (2026-11-19). Ler na partida: arqueira esguia de armadura violeta e cabelo azul com arco alto. Falha: arco com ~1 px em jogo (castanho-escuro sobre chão castanho). Mudança: arco em madeira clara, 1,5x mais grosso, pontas castanhas, fio azul mais grosso. Largura do braço: mantida (braços finos de arqueira). bow PASS (0,47 H); lint 0/0/0; tris 1820; pegada 0,273 -> 0,278 | revisor cego (1 rodada): FAIL (M1, M3, M6, O5): no recorte reduzido o arco ainda lê 1 a 2 px e o disparo quase igual à espera (clipe bow). No close em jogo o arco claro aparece inteiro, o antigo era um risco escuro: melhor mas reprovado |
| seq | leva seq (2026-11-19). Rodada 2 (só modelo): cotovelos e arco mais para fora do corpo (EL_X 0,53 -> 0,70) e arco aberto em planta. Largura do braço: mantida (fina). bow PASS; pegada 0,278 -> 0,341 | revisor cego r2: FAIL (M1, M3, O4, O5): em jogo o arco ainda lê ~2 px e o cabelo azul funde com o disco azul. Fechado como melhor mas reprovado (regra do coordenador: uma rodada e seguir) |
