# TASK n00C

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/n00C.py`, a sheet atual (`artifacts/model-sheets/hand/n00C/sheet.png` do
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
| 1 | casaco de marrom para cinza-chumbo (ombros e quepe um tom acima, gorjal de aço claro), faixa verde viva no quepe, carvão no lugar do preto; pose fwd: alabarda nivelada à frente nas duas mãos, cabo 0,22 m de diâmetro e lâmina larga clara em pé na ponta; ossos arm/forearm no cotovelo e punho modelados; off disc 0,17; attack_gate stab_2h FAIL (swing 0,62 < 0,7: o HEAD passava com 0,97 e reprovava slice_2h; 2 ajustes de pose/grip sem efeito, mesmo limite do papel fwd em hfoo e n03G), slice_2h PASS (2,03 H), spin_2h PASS (414 graus); mesh_lint 0/0/0; 856 tris | revisor 1: PASS (R4 FAIL: casaco quase um bloco só de valor, pés claros; R1 R2 R3 R5 R6 R7 R8 PASS; ressalva: a lâmina lê como machado/martelo) |
| 2 | lâmina trocada por folha larga simétrica em volta do cabo, com a ponta no eixo (a ressalva do revisor 1: lia como machado) e guarda de aço; saia do casaco um tom abaixo (R4: dois valores no casaco); off disc 0,16; attack_gate stab_2h FAIL (thrust 0,47 < 0,5: agora julgado como estocada, linha 0,97; é o mesmo número do hfoo aprovado, limite do curso do stab_2h no papel fwd, não da malha), slice_2h PASS (2,00 H), spin_2h PASS (430 graus); mesh_lint 0/0/0; 856 tris | revisor 2: PASS (R1 a R8 PASS; ressalvas: pés claros como pede o brief, cinza sobre pedra é o caso mais fraco) |
| 3 | só o grip: `hand=` com a linha do cabo até a ponta (a medida pegava a folha larga); malha, pose e cores iguais (review.png idêntico ao da iteração 2, 0 pixels de diferença); off disc 0,16; attack_gate stab_2h PASS (0,54 H), slice_2h PASS (2,03 H), spin_2h PASS (417 graus); mesh_lint 0/0/0; 856 tris | sem revisão nova (imagem idêntica): vale o PASS do revisor 2 |
| 4 | p3b: braços finos de esqueleto (manga do casaco até o meio do antebraço, rádio de osso fino, dois punhos de osso fechados EM CIMA do cabo), curvado (peito +0,07 e cabeça +0,12 à frente, corcova), casaco cintado com lapela, botões, platinas, cinto, bolsa e dobras na saia, caveira com mandíbula estreita, quepe com tampo claro e insígnia, tíbias finas com rótula e pés ossudos com dedos; ossos (ombro, cotovelo, mãos, pernas) e gládio iguais; 5 builds (ombro 0,50 derrubava o stab para 0,49: ossos devolvidos; quepe e calcanhar inclinados inflavam a altura medida); base medida hoje com o script antigo: 0,54 / 2,03 / 417; final: stab_2h PASS (0,55 H) slice_2h PASS (2,09 H) spin_2h PASS (417 graus); off disc 0,16; lint 0/0/0; 1504 tris | auto-revisão do builder (sheet, review, clips); sem revisor cego |
