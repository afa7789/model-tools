# TASK n00V

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n00V.py`, a sheet atual (`artifacts/model-sheets/hand/n00V/sheet.png` do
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
| 1 | pose fwd nas juntas: machado esquerdo nivelado à frente (encurtado depois do primeiro build, off disc 0,22 -> 0,16), machado direito erguido acima do ombro; cabos e lâminas grossos; moicano 1,3x e carmim vivo; ombros lilás; tanga ocre no lugar do azulado; pés escuros; carvão no lugar do preto. off disc 0,16; gate throw PASS; 840 tris; lint 0/0/0 | PASS (R7 FAIL leve: quina do machado erguido em 1a) |
| 2 | p3: troll refeito magro (a nota do coordenador pede alto, magro e curvado): braço 0,52 -> 0,32 m no ombro contra 1,0 m de tronco, cotovelo marcado, braçadeira carvão mais fina, mãos grandes fechadas nos dois cabos com polegar; pernas mais longas (quadril 1,10 -> 1,20) e finas com joelho à frente, canela enfaixada, pé grande de dois dedos; tronco em cunha (cintura 0,50, ombro 1,0), cabeça em planos (queixo, maçãs, crânio que afina, sobrancelha, nariz longo, presas maiores, orelhas longas); fivela, ponta da faixa, tanga em três panos com barra macia nas coxas, bolsa, machado de reserva nas costas. Moicano, os dois machados e as juntas dos braços iguais. off disc 0,16; throw 0,81 PASS; 1172 tris; lint 0/0/0 | auto: R1-R8 ok, pouco curvado |
| 3 | p3: curvado: peito e ombros 8 a 12 cm à frente (junta do ombro em z 0,08), corcova, pescoço à frente; cotovelo direito mais para fora (braço de cima 0,30 -> 0,40 m). off disc 0,17 (o cotovelo alargou a caixa); throw 0,84 PASS; 1172 tris | auto: off disc piorou 0,01 |
| 4 | p3: cotovelo direito de volta para dentro (braço de cima 0,34 m: curto, mas a pose erguida o encurta de qualquer vista). Caixa 3,18 x 2,07 -> 3,20 x 2,07; off disc 0,16; throw 0,81 -> 0,81 PASS; 1172 tris; lint 0/0/0; clips: mãos nos cabos em idle/walk/ataque | auto: R1-R8 PASS; de perto lê troll magro e curvado, não caixa |
