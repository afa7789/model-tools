# TASK builder_elf

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/builder_elf.py`, a sheet atual (`artifacts/model-sheets/hand/builder_elf/sheet.png` do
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
| 1 | casaco em azul-petróleo esverdeado (marrom só nas correias, punhos, barra e botas), faixa creme no lugar do azul vivo, lentes claras, orelhas 1,5x na horizontal, óculos maiores, cajado e tripé engrossados (r 0,045 -> 0,08), luneta com lente âmbar; off disc 0,14; gate stab FAIL 0,40 / chop FAIL 0,49 (o script do HEAD já reprovava: 0,40 / 0,50); 1016 tris | FAIL (R1 R5 R8): sem frente, casaco some no azul, orelhas só de frente |
| 2 | casaco verde-água mais claro, peitilho creme, cajado mais perto do corpo e tripé menor, orelhas varridas para trás (leem de perfil), tubo de plantas nas costas (marca as costas); tentativa de braço direito à frente com prancheta descartada antes da revisão (o idle levava a prancheta à altura da cabeça); off disc 0,06; gate igual (FAIL, pré-existente); 1068 tris | FAIL (R2 R5 R8): cajado balança no walk, tronco fino |
| 3 | orelhas creme maiores, óculos maiores, tronco e casaco mais largos; off disc 0,06; gate igual; 1068 tris | FAIL (R7 R8; R1 R2 R3 R5 PASS) |
| 4 | tronco afinando para a cintura, topo da cabeça facetado, aro de latão em volta da testa, lentes maiores, prancheta creme maior ao lado da coxa, tubo das costas em couro (separa das orelhas); off disc 0,05; gate stab FAIL 0,40 / chop FAIL 0,49 (pré-existente, igual ao HEAD); mesh_lint 0/0/0; 1088 tris | PASS (só R8 falha: óculos e prancheta pouco legíveis do outro lado) |
