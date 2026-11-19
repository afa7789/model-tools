# TASK n00X

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n00X.py`, a sheet atual (`artifacts/model-sheets/hand/n00X/sheet.png` do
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
| 1 | corpo de azul para petróleo; ombreiras, elmo e placa das costas em ouro; leque lima radial de 7 cunhas deitado 50 graus atrás da cabeça (semicírculo em planta), barbatana e nadadeira lima grossas; glaive dourada de lâmina larga deitada e serrilha grossa, haste de bronze 0,22 m (era 0,12 e quase preta), nivelada à frente na direção medida que menos varre no walk; tabardo creme com cruz; saem navy e preto; glaive mais erguida descartada antes da revisão (stab_2h 0,44 a 0,49 H; no HEAD 1,12 H); off disc 0,04; gate slice_2h PASS (0,95 H), chop_2h PASS (1,11 H), stab_2h PASS (1,08 H); mesh_lint 0/0/0; 1212 tris | FAIL (R4, R7; R1 R2 R3 R5 R6 R8 PASS): base não escurece, cabeça e tronco numa massa só em 1a |
| 2 | cauda e base da coluna em petróleo mais escuro, tabardo mais claro; cintura fina (0,33 -> 0,25), ombreiras em rampa, leque sem os raios deitados e mais alto (o pescoço aparece em 1a); off disc 0,04; gate slice_2h PASS (0,91 H), chop_2h PASS (1,06 H), stab_2h PASS (1,03 H); mesh_lint 0/0/0; 1212 tris | FAIL (R2; os outros PASS): glaive baixa e curta no idle, alta e comprida no walk |
| 3 | a linha da glaive passa junto do cotovelo (eixo em que o antebraço gira entre idle e walk): mesma altura e comprimento aparente nos dois clipes; off disc 0,06; gate slice_2h PASS (0,72 H), chop_2h PASS (0,88 H), stab_2h PASS (0,92 H); mesh_lint 0/0/0; 1212 tris | FAIL (R4, R8; R1 R2 R3 R5 R6 R7 PASS): ouro do tronco e da lâmina no mesmo valor, glaive some sobre o ventre do outro lado |
| 4 | ventre e peitoral de ouro para ocre, lâmina em ouro claro (o mais claro do corpo), haste marrom-escura 0,30 m (era 0,22), lâmina 0,2 m mais longa; off disc 0,04; gate slice_2h PASS (0,86 H), chop_2h PASS (1,03 H), stab_2h PASS (1,07 H); mesh_lint 0/0/0; 1212 tris | FAIL (R5; os outros 7 PASS). NÃO APROVADA em 4 revisões: fica esta versão (a melhor: cada revisão reprovou um item diferente e as três anteriores deram R5 PASS com o corpo no mesmo lugar). O que resta: petróleo da cauda e dos braços com pouco contraste no disco azul (3b) e glaive saindo do disco no walk (3d/3e) |
| 5 | escamas, braços e cauda de petróleo para verde-jade (cauda um degrau mais escura); glaive mais curta na mesma linha (2,3 m; era 2,7: com 2,0 m o slice_2h caía a 0,56 H); off disc 0,05; gate slice_2h PASS (0,76 H), chop_2h PASS (0,93 H), stab_2h PASS (0,96 H); mesh_lint 0/0/0; 1212 tris | revisor 5: FAIL (R5: o corpo lê nos dois discos, mas fica no alto do disco, com a lâmina na borda e a cauda saindo; os outros 7 PASS) |
| 6 | cauda mais curta e mais reta, nadadeira menor (fica dentro do disco); glaive a 40 graus para baixo descartada antes da revisão (slice_2h 0,68 H e pose diferente entre idle e walk); off disc 0,05; gate slice_2h PASS (0,76 H), chop_2h PASS (0,93 H), stab_2h PASS (0,96 H); mesh_lint 0/0/0; 1212 tris | revisor 6: PASS (R4 FAIL: ouro, jade e lima em valor parecido, base pouco escura; R1 R2 R3 R5 R6 R7 R8 PASS; ressalva: a glaive ainda sai um pouco do disco em 3b/3c). APROVADA |
| 7 | p3b (acabamento): a medida do grip lia o CONTRAPESO como ponta (mais alto que o punho no descanso): os três ataques golpeavam com o cabo; agora `hand="R:-0.16,1.03,-0.52"` fixa a lâmina. Glaive transladada (mesma direção e 2,3 m) para a haste passar PELO punho direito (passava 0,3 m ao lado): punho fechado na haste (P.fist) e a segunda mão dos ataques de duas mãos cai nela; punho esquerdo em P.fist; braços em cunhas (0,18 -> 0,145 -> 0,14) com cotoveleira; braço direito 11% mais longo e punho mais à frente (a estocada com a lâmina à frente media 0,48 H). off disc 0,03; gate slice_2h PASS (1,62 H; era 0,76), chop_2h PASS (1,65 H; era 0,93), stab_2h PASS (0,50 H, no limite; era 0,96 com o cabo à frente); mesh_lint 0/0/0; 1436 tris | sem revisor nesta rodada (coordenador) |
