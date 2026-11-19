# TASK h05H

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/h05H.py`, a sheet atual (`artifacts/model-sheets/hand/h05H/sheet.png` do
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
| 1 | asas novas (3 panos + nervuras douradas grossas), chifres 1,2x, braços na pose stealth, paleta sem preto; off disc 0,00; dual_chop PASS; 1136 tris | PASS 8/8 (obs.: de frente a membrana fica de canto) |
| 2 | p3: asas deitadas para trás (plano com normal ~ (0,4; 0,65; 0,65): pulso atrás e no alto, ponta para fora, ponto baixo ao lado do cotovelo) dentro da mesma caixa: de frente a membrana violeta aparece inteira (2c/3f), antes só as nervuras de canto; braços em cunha mais finos e fortes (0,21 -> 0,19 no ombro, 0,14 no cotovelo), cotovelo, manopla mais justa com aro dourado; chifres, nervuras e garras iguais; off disc 0,00; attack_gate dual_chop 0,92 -> 0,92 PASS; 1216 tris; caixa 3,48 x 2,62 -> 3,48 x 2,60 | auto: R1-R8 PASS (perfil: nervuras internas cobrem a membrana) |
| 3 | p3: nervuras internas mais finas (pulso-baixo 0,12 -> 0,075, raiz-baixo 0,09 -> 0,06; as da borda ficam grossas): mais membrana à vista de perfil; off disc 0,00; dual_chop 0,92 PASS; 1216 tris; lint 0/0/0; largura 3,55 -> 3,51 | auto: R1-R8 PASS (de perfil o pano de cima ainda lê como barra dourada; o de baixo mostra a membrana) |
| 4 | p3: a asa deitada da it. 2-3 piorava o perfil (o pano de cima virava barra dourada, o triângulo atrás do corpo sumia): trocada por asa em TENDA (pulso para o lado e para cima, ponta varrida para trás, ponto baixo de volta ao lado, dobra na aresta raiz-ponta), escolhida pela área de membrana projetada na câmera de partida com a inclinação do papel (frente 0,29 -> 1,08; perfil perto 0,28 -> 1,04; perfil longe 1,16 -> 1,03); nervuras da borda grossas, as internas finas; braços da it. 2 ficam; off disc 0,01; attack_gate dual_chop 0,92 -> 0,92 PASS (todos os campos iguais ou melhores); 1240 tris; lint 0/0/0; caixa 3,48 x 2,62 -> 3,48 x 2,58, largura 3,55 -> 3,62 | auto: R1-R8 PASS (perfil 3b/3c: triângulo violeta com moldura dourada acima do corpo, como antes; de frente 2c/3f a membrana aparece em faixa entre as nervuras: melhor que antes, ainda parcial) |
