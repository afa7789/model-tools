# TASK hrif

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/hrif.py`, a sheet atual (`artifacts/model-sheets/hand/hrif/sheet.png` do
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
| 1 | pose fwd: fuzil 3,4 m nivelado (coronha atrás do corpo), capuz-capa marrom larga com topo claro, lanterna azul-clara no alto das costas, bipé claro em V sob o cano, botas/luvas carvão | FAIL: R3 (cano 1-2 px, aço afunda na pedra), R8 (bipé claro lê como baioneta) |
| 2 | cano e telha com o dobro da espessura (3 px), aço claro A2A8B2 com freio de boca carvão, bipé curto em aço médio colado sob o cano junto da telha | PASS 8/8 (ressalvas: lê quase bazuca, lanterna azul fraca na praça, ombros da capa simétricos) |
| 3 (disco) | correção de disco: fuzil encurtado de 3,36 para 2,80 m e recuado (coronha em cunha 0,4 m para trás da capa, mãos do meio para a frente, bipé junto da boca); off disc 0,38 -> 0,14 u; 0,8 x profundidade 2,29 <= 2,75; attack_gate shoot_2h PASS; hand= calculado do pulso à boca | PASS (só R7 falha: ombros em degrau em 1a; R6 marginal: lanterna azul fraca; ressalva: cano lê tubo) |
| B1 | variante B (tools/blender/variants/hrif_b.py): mesma pose/paleta/peças, frusta de 11-12 lados, membros e capa em 2-3 segmentos, chanfros; 1972 tris antes, decimate=0.3 -> 708 | PASS 8/8 (R6 fraco) |
| 4 | p3: fuzil com perfil de fuzil (coronha funda com soleira, punho fino, caixa do ferrolho, telha clara, cano de aço que afina, freio de boca curto, luneta com lente azul, bipé aberto pendurado em aço médio) e encostado no flanco esquerdo (antes atravessava o tronco); lanterna azul maior e quase no centro das costas (os dois lados a veem); capa assimétrica (comprida à esquerda, dente curto à direita, bico do capuz caído para a esquerda), pala do capuz, cachecol; tronco afinando, cinto com fivela e cartucheiras, saia com 3 dobras; braços finos com cotovelo, luvas fechadas no fuzil com polegar; joelho à frente, bota com dobra, biqueira e sola; ombro direito à frente. off disc 0,15; attack_gate shoot_2h strike 0,60 H line 0,49 root 0,15 PASS (antes 0,57 / 0,47 / 0,15); 1240 tris | autoavaliação: R1-R8 passam; tampa escura da lanterna abria um furo no azul visto de cima |
| 5 | p3: tampa da lanterna pequena em latão (o azul fica inteiro visto de cima), freio de boca mais curto e fino. off disc 0,15; attack_gate shoot_2h strike 0,60 H PASS; caixa 2,76 x 2,91 (antes 2,75 x 2,87); 1240 tris | autoavaliação: R1-R8 passam (R3: cano ~3 px, ainda robusto por exigência dos 3 px; R6 mais forte nos dois lados); sem revisor cego nesta rodada |
| 6 | p3: luneta levada para a frente da capa (antes só a lente aparecia: o tubo ficava debaixo da capa), sobre a caixa e a telha; ombros da capa em rampa até o capuz e barra da capa virada para dentro (R7 da última revisão: ombros em degrau); calcanhar da sola mais curto. off disc 0,15; attack_gate shoot_2h strike 0,596 H (antes 0,567) line 0,49 root 0,148 PASS; caixa 2,76 x 2,91 (antes 2,75 x 2,87), largura 1,66 (antes 1,64); 1264 tris | autoavaliação: R1-R8 passam; R7 ainda é o mais fraco (a capa larga faz um bloco no peito em 1a); limite conhecido que continua: no shoot_2h o braço de apoio sobe acima da cabeça por 2-3 quadros (igual ao antes); sem revisor cego nesta rodada |
| 7 | p3-fix: proporção refeita para atirador alto e fino: quadril 1,08 -> 1,30 (pernas 47% da altura), tronco estreito (ombro 0,39, cintura 0,27), casaco verde comprido com cintura e barra aberta; a capa-capuz que engolia o corpo virou capa CURTA só nos ombros com capuz claro em ponta; braços finos (0,135 -> 0,09) com antebraços para a frente; fuzil de 2,6 m nivelado na altura do peito, abaixo da barra da capa (o comprimento todo lê de perfil), cano claro mais comprido; lanterna azul menor mas ainda no alto, atrás do ombro; mochila pequena. 1 build. off disc 0,19; attack_gate shoot_2h strike 0,607 H root 0,148 PASS (antes do p3 0,567); altura 2,75 -> 2,75; 1212 tris | autoavaliação T1 met (cano ~3 px em 3a/3b/3c), T2 met, T3 met, T4 met (capuz claro, casaco oliva, botas escuras, cano claro), T5 met (lanterna azul ~3x3 px no alto); off disc no limite (0,19) |

Experimento A/B: A (cunhas) 704 tris, B (rico + decimar 0,3) 708 tris. Revisor pareado cego, 2 rodadas com a ordem trocada: 2 x 0 para A,
por margem pequena (facetas maiores e mais limpas, boca do fuzil em bloco); na linha 4 (720p) empate nas duas. `units/hrif.py` = variante A.
| seq | leva seq (2026-11-19). Só clipe (modelo e largura dos braços iguais): a mão de apoio é resolvida sobre a arma nos golpes de duas mãos (hand_unit._hold: IK de dois ossos no esqueleto da própria unidade, alvo preso ao antebraço da arma). shoot_2h PASS; pior desvio 0,88 | comparação cega: claramente melhor (antes o punho subia acima da cabeça) |

## Leva sequencial (2026-11-20)
Precisa ler a 22 px: atirador de elite camuflado (capa marrom larga e rasgada) com fuzil longo e fino.
Falha: capa = bonezinho claro; cano grosso de aço claro lê tubo de lançador no ombro (revisor: 'bazuca', fuzileiro genérico).
Mudança: manto largo nos ombros + pano de camuflagem caindo pelas costas com barra em tiras e remendos; capuz marrom maior com topo claro; cano mais fino e escuro, telha de madeira clara mais longa.
| seq2 | leva sequencial (2026-11-20): manto largo nos ombros + pano de camuflagem pelas costas com barra em tiras e remendos, capuz marrom maior de topo claro; cano mais fino e escuro, telha clara mais longa. shoot_2h PASS; off disc 0,19; lint 0; tris 1320; pegada 0,379 -> 0,404 | antes FAIL (M2 lê lançador/fuzileiro genérico, O6); r1 PASS (lê SNIPER; só O5: bipé fino) |
