# TASK h03A

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/h03A.py`, a sheet atual (`artifacts/model-sheets/hand/h03A/sheet.png` do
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
| 1 | escudo-torre centrado à frente em três facetas (abas para trás) com borda clara; lanterna âmbar no topo do escudo; faca larga e clara apontando à frente (`hand=` próprio); capacete e ombros claros; carvão no lugar do preto. 780 tris | PASS (R7 leve: escudo retangular de frente em 1a) |
| 2 | p3: escudo-torre com contorno (cumeeira no topo, cantos de baixo chanfrados, abas dobradas mais curtas, borda clara nas duas águas, borda escura embaixo), cruz creme maior com umbo de aço no cruzamento, lanterna âmbar na cumeeira (mesma altura); braço esquerdo refeito: antes o braço de cima tinha 0,29 m contra 0,60 do direito, agora os dois ~0,52 m, cotovelo marcado, luva fechada na barra de empunhadura atrás do escudo; ossos arm.L/forearm.L postos no cotovelo novo; braços 0,42 -> 0,34 m (tronco 1,0); faca com guarda e luva fechada no cabo (osso e `hand=` do braço direito intactos); ombros caídos em cunha, cinto com fivela, casaco 8 cm mais curto em panos, bolsas em cunha, cano de bota dobrado, joelho 5 cm à frente, pés 2 cm mais abertos. Caixa 2,71 x 1,59 igual; off disc 0,12; stab 0,51 -> 0,51 PASS; shield_bash 0,46 -> 0,54 (thrust passa; continua FAIL só por root 0,21 > 0,15, que já era assim: é do clipe, spec root 0,22); 1128 tris; mesh_lint 0/0/0; C901 ok; clips: escudo à frente no idle e no walk, mão na barra | auto: PASS 8/8 (R7 com margem: 1a já não é retângulo) |
| 3 | p3-fix: escudo-torre grosso (0,22 m), afastado do tronco e inclinado 24 graus (topo para trás): a face aparece nos dois perfis (2a e 2d); borda clara saliente em toda a volta, abas mais abertas, faixa creme larga que dá a volta nas abas + haste da cruz + umbo; faca de trincheira 0,95 m x 0,40 m em aço claro, à frente na altura do cinto, antebraço direito na linha da faca (ossos e hand= recalculados). 2 builds de revisão + 1 só de gate (o primeiro deu stab 0,47 FAIL; braço direito alongado para trás resolveu). Altura 2,71 igual; off disc 0,17; stab 0,53 PASS (base 0,51); shield_bash 0,56 FAIL só por root 0,21 (já era); 1196 tris; mesh_lint 0/0/0 | auto: T1 ok (faca e escudo, dos dois lados), T2 ok, T3 ok, T4 ok, T5 ok (lanterna âmbar) |
