# TASK o00E

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/o00E.py`, a sheet atual (`artifacts/model-sheets/hand/o00E/sheet.png` do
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
| 1 | laje de branca para pedra média (saíram as duas folhas de gelo que cobriam as faces largas); fenda laranja com 0,30 m nas faces estreitas e continuada na face de cima; coroa em 3 blocos 1,3x em degraus só na metade da frente; off disc 0,04; keyed_pulse PASS; lint 0/0/0; 1172 tris | FAIL (R1: bloco sem frente; R3: fenda colada na borda, 2 a 3 px; R7: perfil retangular; R8: coroa em degraus não se lê) |
| 2 | topo em cunha que sobe para a frente (2 renders: no segundo a laje também tomba para a frente); fenda continuada no chanfro de trás e rasgando em zigue-zague as duas faces largas (0,36 m); bloco da frente da coroa com o dobro dos outros, pontas de gelo maiores; base da laje mais escura; aletas mais curtas (de cima tapavam as faces largas); rastro de nuvem para trás; off disc 0,13; keyed_pulse PASS (0,80 H); lint 0/0/0; 1328 tris | PASS 7/8 (R8: a coroa em degraus não se distingue na linha 3, e o revisor leu a frente do lado do rastro de nuvem) |
| 3 | fase 3: coroa em três pilares mais largos que a laje (0,72 m), separados e com degraus maiores (4,6 / 3,98 / 3,42 m), cada um com tampo claro grosso; proa de âmbar à frente no alto (diz para onde olha); rastro de nuvem mais curto e baixo (2 tufos). off disc 0,03; gate keyed_pulse PASS (0,84 H); lint 0/0/0; 1308 tris, 83 peças | sem revisor (julgado pelo builder: degraus leem em 2a/2d e 3b/3c) |
| 4 | revisão cega r1 FAIL R4,R5,R10,R11 (fila de bolas brancas na base como pedestal, base mais clara que o topo, corpo cinza some na pedra): sai a fila de 16 tufos brancos; ficam 5 tufos grandes fundidos atrás da laje, no alto, cinza-azulados (só um claro por cima); embaixo fica a quilha escura (pés escuros, corpo no ar); laje em cinza-azul mais claro (separa do ladrilho de pedra). Coroa, proa e rasgo âmbar iguais. off disc 0,04; gate keyed_pulse PASS (0,84 H); lint 0/0/0; 748 tris, 55 peças | sem revisor nesta versão (julgado pelo builder) |
| seq | leva seq (2026-11-19). Ler na partida: monólito de pedra voador com fenda laranja, pousado em nuvem. Falha: bloco escuro sob a laje lia pedestal. Mudança: a quilha preta vira uma ponta de pedra que afina, envolta por um anel de cinco tufos de nuvem clara. keyed_pulse PASS; lint 0/0/0; tris 936; pegada igual | revisor cego: M1 a M5 e todos os O passam; o pedestal sumiu (lê pousado em nuvem). FAIL só em M6: o golpe keyed_pulse da família tomba o corpo inteiro (torso 52 graus) em vez de pulsar. Melhor mas reprovado; falta o clipe |
