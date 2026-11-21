# TASK n01L

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n01L.py`, a sheet atual (`artifacts/model-sheets/hand/n01L/sheet.png` do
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
| 1 | casaco de marrom para cinza-campanha azulado (ombros um tom acima, capacete de aço claro), carvão no lugar do preto; pose fwd: fuzil longo 2,85 m (1,5x) nivelado à frente nas duas mãos, coronha larga atrás do quadril, freio de boca claro; mochila oliva-escura com a lanterna verde no topo, no eixo do corpo; ossos arm/forearm no cotovelo e punho modelados; off disc 0,14; attack_gate shoot_2h PASS; mesh_lint 0/0/0; 892 tris | revisor 1: PASS (R1 a R8 PASS; ressalvas: pés claros como pede o brief, walk pouco distinto do idle) |
| 2 | rodada 3 (p3d): mangas de atirador mais finas, afinando até o cotovelo (eram 0,2 x 0,24, largas para um atirador), cotoveleira, punho da manga aberto com o osso fino saindo, punhos fechados com polegar no fuzil; off disc 0,14; gate shoot_2h PASS; mesh_lint 0/0/0; 1116 tris | sem revisor cego nesta rodada (o coordenador revisa) |
| 3 | revisor cego r1 FAIL (R8: nenhum sinal de esqueleto): face de caveira clara com órbitas escuras sob o capacete (era grade escura), manga só até o meio do antebraço (osso à mostra), barra do casaco mais curta (canelas de osso), osso mais branco; off disc 0,14; gate shoot_2h PASS; mesh_lint 0/0/0; 1140 tris | aguarda nova revisão |
| 4 | revisor cego r2 FAIL (R4 pés creme, R11 tampa preta acima da cabeça): botinas e polainas escuras, capacete um tom acima, mochila e lanterna mais baixas e menores (topo em 2,33, capacete 2,72); off disc 0,14; gate shoot_2h PASS; mesh_lint 0/0/0; 1180 tris | aguarda nova revisão |
