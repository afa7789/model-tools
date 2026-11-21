# TASK o002

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/o002.py`, a sheet atual (`artifacts/model-sheets/hand/o002/sheet.png` do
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
| 1 | pose fwd (machado nivelado à frente nas duas mãos, juntas arm/forearm no cotovelo e punho); capuz pontudo e gola larga rasgada em ferrugem (era preto); machado 1,5x de cabo grosso e lâmina larga deitada com fio creme; botas/cinto em carvão; lampião âmbar no topo da mochila (acento), fenda dos olhos acesa; off disc 0,12; 1100 tris | sem revisor (olhei eu: gola engolia o corpo, machado curto) |
| 2 | gola menor (ombros verdes à vista), machado mais longo à frente e pomo mais atrás (equilíbrio no disco); off disc 0,18; chop PASS (2,41), slice_horizontal PASS (2,26); lint 0/0/0; 1100 tris | PASS 7/8 (R7 FAIL: ombros e cabeça quadrados em 1a; notas: lampião pequeno; os dois pontos claros ao lado da cabeça são as presas do concept, não chifres) |
| nota | altura da caixa: 2,874 m instalado -> 2,911 m (corpo, TOP e juntas iguais; o instalador recalcula scale). clips.png: chop e slice_horizontal leem como machadada a partir da pose de duas mãos. Ícone: capuz com gola rasgada bate | |
| 3 | p3: capuz em planos claros (aba de seis faces que abre, copa e ponta caída para trás, topo em ferrugem claro); fenda dos olhos acesa larga (0,40 m) e lampião âmbar 1,4x no topo da mochila; ombros em cunha (deltoide que desce do pescoço em rampa, sem o canto quadrado: 1a virou um A), cotovelo marcado, antebraço que afina até o punho; as duas mãos são punhos fechados com polegar em volta do cabo; cintura mais fina, cinto e fivela em cunha, saiote em A com abas de couro à frente e atrás (coxas não furam o saiote), bota com bico em cunha; 3 builds (os 2 primeiros subiam a caixa a 2,95 m e baixavam o gate: ponta do capuz corrigida); off disc 0,18; chop PASS (2,41 = antes), slice_horizontal PASS (2,26 = antes); lint 0/0/0; 1260 tris; caixa 2,909 x 2,679 (era 2,911 x 2,679) | auto: R1-R8 PASS (R7: 1a sem ombro a 90 graus nem cabeça em caixa; R6: âmbar lê em 3a-3e dos dois lados); sem revisor cego nesta rodada |
| 4 | p3-fix: machado de barba (cabo que passa da cabeça, olho escuro e grosso = degrau cabo/cabeça, pescoço estreito, lâmina em leque com barba, fio em arco creme-osso mais escuro); cintura 0,44 -> 0,38 e peito mais estreito, gola em cone mais fechado com a barra escura por dentro (sem laje a 90 graus), braços que afinam até o cotovelo e o punho (0,30 -> 0,26/0,16), pernas com joelho em cunha e bota escura que afina até o tornozelo, pé escuro, mochila em saco de 3 planos; 1 build; off disc 0,18; chop PASS (2,31; era 2,41), slice_horizontal PASS (2,16; era 2,26): caíram 0,10 porque a lâmina nova é mais curta, seguem muito acima do limiar 0,7; lint 0/0/0; 1276 tris; altura 2,911 -> 2,889 | auto: T1-T5 atendidas |
| pedido 2026-11-20 | machado numa mão só (pedido do usuário): a direita segura o cabo erguido a ~50 graus para a frente, o fio virado para a frente e um pouco para fora; o antebraço avança só ~40 graus do pendurado (os golpes partem e voltam ao braço pendurado da família: com o antebraço deitado à frente, entre um golpe e outro o machado ia para trás, visto em jogo na 1a tentativa); a esquerda pende ao lado com punho fechado vazio; braços ~20% mais finos; cabeça do machado a 0,8 e cabo mais curto (off disc 0,16; o machado longo dava 0,32 OVER); hand=R; idle/walk fwd -> shoulder; chop PASS 1,19 H, slice_horizontal PASS 1,21 H (eram 2,31/2,16 com o machado de duas mãos maior); o machado não cruza tronco, cabeça nem coxas no idle, walk e nos dois golpes (antes cruzava no idle e no walk); cruza no spell cast_raise (o Grunt não tem habilidade: o clipe não toca) e na morte; lint 0/0/0; 1276 tris; pegada 0,498 -> 0,488 | cego antes/depois (sonnet), 2a rodada com a ficha sem esquerda/direita e contagem de mãos: depois ganhou (depois PASS, 1 mão; antes 2 mãos). A 1a rodada (r3) foi descartada: o juiz trocou qual versão tinha uma mão |
