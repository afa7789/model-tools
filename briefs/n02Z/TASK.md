# TASK n02Z

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/n02Z.py`, a sheet atual (`artifacts/model-sheets/hand/n02Z/sheet.png` do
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
| 1 | corpo petróleo-esverdeado com faixa dorsal clara (fora da areia e da terra), barbatanas dorsais laranja mais grossas, lanterna 1,3x com vidro laranja nos quatro lados (tampa e base carvão, topo na mesma altura), fenda da boca maior; off disc 0,02; gate hawk PASS 0,43 H; mesh_lint 0/0/0; 1120 tris | PASS 8/8 |
| 2 | p3: cabeça de salamandra no lugar do bloco carvão (crânio e focinho em cunha na cor do corpo, placa de capacete só no topo, olhos claros dos dois lados, fenda laranja ao longo do focinho), tampa da lanterna menor; off disc 0,04; gate hawk PASS 0,43 H; mesh_lint 0/0/0; 1188 tris | sem revisor (julgado pelo builder) |
| 3 | p3 r2 (revisor cego: R3,R5,R8,R9,R11): lanterna maior com painel de vidro claro em cada lado, pousada no meio do dorso num talo curto e presa ao tronco (na cauda ela balançava para trás no idle), tampa laranja (nenhum quadrado escuro de cima), cauda curta erguida; corpo mais claro e orla creme ao longo do flanco e do ventre até o queixo; boca aberta com garganta laranja visível de lado; pernas mais grossas nascendo de um ombro/anca no corpo, patas menores em cinza-petróleo médio; 3 builds (a 3a só trocou a tampa); off disc 0,06; gate hawk PASS 0,48 H; mesh_lint 0/0/0; 1336 tris | aguardando revisor |
| 4 | p3 r2 correção do coordenador: lanterna de volta à ponta da cauda erguida (identidade do concept), presa ao osso da cauda como na iteração 2, e as quatro barbatanas dorsais de volta; ficam do r2: lanterna maior com painel de vidro claro em cada lado e tampa laranja, corpo mais claro com orla creme, boca aberta com garganta laranja, pernas grossas nascendo do corpo com patas menores, cabeça de salamandra; off disc 0,04; gate hawk PASS 0,43 H; mesh_lint 0/0/0; 1416 tris | aguardando revisor |
| 5 | p3 r3 (R11, a queixa original do usuário): placa de capacete e nasal carvão retirados da cabeça e da nuca; no lugar, uma crista fina do crânio no tom claro do dorso; a cabeça é uma só, nas cores do corpo, com os olhos claros; resto igual (lanterna na cauda); off disc 0,04; gate hawk PASS 0,43 H; mesh_lint 0/0/0; 1416 tris | aguardando revisor |
