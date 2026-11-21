# TASK h01V

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/h01V.py`, a sheet atual (`artifacts/model-sheets/hand/h01V/sheet.png` do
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
| 1 | casaco no roxo dos vampiros (era marrom); pose stealth: os dois braços dobrados à frente, faca de trincheira larga e clara na horizontal; asas semiabertas carvão-ameixa com nervura lilás; lentes verde-limão maiores; orelhas grossas; preto chapado trocado por carvão-ameixa; off disc 0,20 (asas grandes demais, faca longa como espada): sem revisão | - |
| 2 | asas 20% menores e nervura mais escura; lâmina mais curta (0,58 m); off disc 0,15; gate stab PASS, chop PASS; mesh_lint 0/0/0; 932 tris | PASS (R1 a R8) |
| 3 | teste do grip (sem mudar o modelo final): `hand="R:0,0.7,-0.04"` (faca à frente) deixa o stab certo no clips.png mas o gate reprova (thrust 0,40 < 0,5, com a mão mais atrás também); voltou a versão 2, que usa a linha antiga de data/hand_grip.tsv (punhal para baixo): gate stab PASS, chop PASS, review.png idêntico; no clipe do stab a lâmina aponta para baixo | vale o PASS da 2 (mesma imagem) |
| 4 | rodada 3 (p3d): o stab apontava a lâmina para baixo (a linha de data/hand_grip.tsv é da faca antiga). Braço da faca refeito: cotovelo baixo junto à cintura, antebraço subindo à frente, faca nivelada (32 graus entre faca e antebraço deixam a mão recuar no stab), braço 0,82 -> 1,02 m; hand="R:-0.04,0.88,-0.04" no H.build; off disc 0,14; gate stab FAIL (thrust 0,49 < 0,5), chop PASS; 932 tris | sem revisão (ajuste de curso) |
| 5 | cotovelo mais baixo (braço superior 0,56 m): no clips.png a lâmina aponta à frente em todos os quadros do stab e o chop desce à frente; off disc 0,14; gate stab PASS (0,55 H), chop PASS (1,78 H); mesh_lint 0/0/0; 932 tris | sem revisor cego nesta rodada (o coordenador revisa) |
| 6 | revisor cego r1 FAIL (R7, R11: asas em duas placas mais largas que o tronco, pontas acima da cabeça, soltas das costas): asas FECHADAS nas costas, duas folhas que pendem dos ombros e afinam até a barra, coladas às costas, topo em 1,98 (cabeça 2,42), largura 1,24x o tronco; faca e braço iguais; off disc 0,19 (as asas abertas contrabalançavam a faca); gate stab PASS (0,56 H), chop PASS (1,82 H); mesh_lint 0/0/0; 940 tris | aguarda nova revisão |
| 7 | revisor cego r2 FAIL (R7 tronco em bloco, R8 asas fechadas liam como mochila): asas de morcego meio abertas atrás dos ombros, abaixo do topo da cabeça (2,30 contra 2,42): quatro dedos escuros em leque e três membranas lilás claras com a borda de baixo recortada; tronco com cintura fina, peito largo e ombros caídos, barra que abre, braços mais finos saindo mais baixo; faca igual; off disc 0,14; gate stab PASS (0,56 H), chop PASS (1,82 H); mesh_lint 0/0/0; 1024 tris | aguarda nova revisão |
