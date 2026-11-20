# TASK h02Y

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/h02Y.py`, a sheet atual (`artifacts/model-sheets/hand/h02Y/sheet.png` do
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
| 1 | Repintado azul-esverdeado escuro, poça clara 1,25x, crista de espuma maior (mesma altura de caixa), conchas laranja 1,2x, um espinho grosso por ombro, espinhos de punho e tiras finas removidos; off disc 0,00; chop_2h PASS 0,89, spin_2h PASS 0,81 (no HEAD reprovava: arm 0,41); 956 tris | FAIL (R4 espuma branca grande e poucos valores, R8 ombreiras/conchas só de um lado) |
| 2 | Espuma mais estreita e menos branca, peitorais/onda mais claros, punhos mais escuros, ombreiras maiores e marrom mais claro, conchas viradas para cima e para fora; off disc 0,00; chop_2h PASS 0,89, spin_2h PASS 0,81; mesh_lint 0/0/0; 956 tris | PASS (R4 falha: crista quase branca, punhos muito escuros) |
| 3 | REFAZER (pedido do usuário 2026-11-19): corpo líquido. Reescrito sem ombreiras, conchas nem punhos: coluna d'água alta e esguia, crista central que quebra à frente, duas cristas de ombro enroladas e barbatana de onda atrás, todas com espuma; teal profundo, poça escura pequena em lobos, gotas; braços em jato com respingo em leque. Pesos por altura (ondula nos clipes). Os gates reprovavam por `gap` (0,30/0,37) com os jatos longe dos ossos: juntas do braço postas na dobra da malha; off disc 0,05; chop_2h PASS 0,61, spin_2h PASS 376 graus; mesh_lint 0/0/0; 968 tris | PASS (R6 falha: acento aqua escurecido para separar do h02X não lê como ponto saturado) |
| 4 | FASE 3 (2026-11-19): mesma massa lisa, a mais alta: gancho central com capa de espuma em bolhas e duas cristas de ombro baixas e redondas (no lugar das conchas); saíram a barbatana e as línguas de respingo do antebraço (o revisor leu espinhos de outra espécie); K=0,80 (escala 1,14); off disc 0,11; chop_2h PASS 0,69, spin_2h PASS 364 graus; mesh_lint 0/0/0; 1984 tris | ver relatório da fase 3 |
| 5 | FASE 3, passe final: dois revisores cegos nas fotos do jogo (com e sem o shader) leram gelo/cristal por causa das faixas de tom empilhadas e dos filetes claros: a massa fica de UM tom (mais escura só onde empoça), espuma só no bulbo da crista, sem filetes, pé mais largo que assenta; gates PASS; mesh_lint 0/0/0 | sem revisão nova (limite de subagentes atingido): pacote em artifacts/review/models-p3/elemental |
| seq | leva seq (2026-11-19). Ler na partida: o MAIOR elemental de água, um vagalhão. Falha: lia cristal/gelo e mão; mesmo tamanho do h02X. Mudança: refeito no kit hand_parts_water, 1,2x a altura do h02X na tela, teal mais escuro, crista central alta, duas cristas de ombro grandes, uma crista larga no dorso que cai para trás (três jorros finos liam dedos e saíram), cauda de onda. chop_2h PASS (0,99 H), spin_2h PASS (371 graus); lint 0/0/0; tris 2000 aprox.; pegada 0,415 -> 0,647 | comparação cega antes x depois em jogo: a nova é claramente melhor (água/gel com crista; a antiga lia gelo em blocos e mão). Revisão completa em espera pelo mesmo motivo do h02W |
| seq | leva seq (2026-11-19). Shader novo e colisão no teto. Rodadas: vagalhão com jorro alto no dorso e cristas de ombro (lia luva/polegar); final: parede de onda LARGA e a mais alta das três (YK 1,16) com linha comprida de espuma por cima e uma segunda onda mais baixa atrás, braços claros à frente. Uma variante com dorso em rampa, pé escuro e ponto ciano perdeu por pouco na comparação cega (pé lia pedestal). Largura do braço: jorros de 0,3, mais finos que o corpo. chop_2h PASS (1,05 H), spin_2h PASS (384 graus); lint 0/0/0; pegada 0,415 -> 0,546 | revisor cego, 3 revisões completas com o shader novo: FAIL (M1, M2 luva, M3, M6) / FAIL (só M1 + O1, O3; material água, braços e golpe passam) / FAIL (M3, M5, M6, O6). NÃO aprovada. Comparação cega de três versões: a parede larga (2a revisão) é a melhor; a antiga lia gelo e mão. Fica a parede larga |
