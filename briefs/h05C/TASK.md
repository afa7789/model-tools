# TASK h05C

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/h05C.py`, a sheet atual (`artifacts/model-sheets/hand/h05C/sheet.png` do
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
| 1 | pose fwd: fuzil 4,26 m (1,5x) nivelado no antebraço direito, coronha recuada atrás do corpo, cano grosso em aço claro com boca escura, luneta âmbar grande com anéis de latão à frente do capacete, capacete e ombros um tom acima; hand= próprio | PASS (só R8 falha: lê lança-foguete, luneta parece coaxial ao cano e coronha na altura do ombro; R3 e R7 marginais) |
| 2 (disco) | correção de disco: fuzil encurtado de 4,26 para 3,06 m e equilibrado em volta do corpo (coronha em cunha mais grossa que o cano, cano afinado para 0,26-0,28 m, boca menor, luneta menor, levantada 0,52 m e levada para a frente do capacete); off disc 0,31 -> 0,14 u; 0,8 x profundidade 2,50 <= 2,55 (era 3,40); attack_gate shoot_2h PASS; hand= calculado do pulso à boca | PASS 8/8 (R3, R5, R8 apertados; ressalvas: ainda lê bazuca, luneta tão grossa quanto a arma, cano 1-2 px some na pedra, lanterna amarela do cinto compete com o acento) |
| 3 | p3: fuzil refeito para ler fuzil, mesma linha e mesmas pontas (BUTT/TIP iguais): cano LONGO e fino (0,15-0,17 m; era 0,26-0,28) em aço bem claro (CDD2D8: não some na pedra), boca e massa de mira escuras, culatra escura com ferrolho, telha curta de madeira, coronha de madeira em cunha de verdade com soleira (0,21 m de largura; era um bloco de 0,34 x 0,60 que lia tubo de bazuca) à vista atrás do ombro direito; luneta âmbar fina (0,21 m; era 0,42) com ocular e objetiva de latão, 0,5 m ACIMA do cano com 0,25 m de folga à vista e dois suportes; luvas fechadas no punho e na telha (palma, dedos, polegar); braços 0,46-0,52 -> 0,33 m (atirador: finos; tronco 1,1) em duas cunhas com cotovelo e punho; ombros caídos em cunha, tronco afina na cintura (0,92 -> 0,84), casaco em panos, mochila de lona nas costas, joelho 5 cm à frente. Caixa 2,55 x 3,13 -> 2,55 x 3,12 (0,8 x 3,12 = 2,50 <= 2,55); off disc 0,14; shoot_2h PASS, move 0,58 -> 0,56 e strike 0,60 -> 0,58 (limiar 0,10; caiu porque o vértice mais distante era a objetiva gorda da luneta, que é justamente o que saiu); 1444 tris; mesh_lint 0/0/0; C901 ok; clips: as duas mãos no fuzil no idle e no walk; no shoot_2h o braço de apoio sobe e o fuzil rola 2 quadros (já era assim antes: limite do clipe) | auto: PASS 8/8 (R8: lê fuzil com luneta; 3a mostra cano claro + luneta âmbar separada + coronha) |
| 4 | p3-fix: cano largo (0,32 x 0,22 m; era 0,15) em aço claro, coronha e telha mais cheias, luneta fina 0,56 m acima; platinas âmbar nos dois ombros (acento no alto); proporção de atirador: quadril 0,85 -> 1,00, joelho 0,50 -> 0,58, cintura 1,22 -> 1,36 (pernas longas, tronco curto), tronco 0,70-1,00 de largura, ombros em cunha, braços 0,27 m iguais, pernas e botas mais finas. 1 build. Altura 2,55 igual; off disc 0,14; shoot_2h PASS (strike 0,55; base 0,60; limiar 0,10); 1468 tris; mesh_lint 0/0/0 | auto: T1 ok, T2 ok, T3 ok (esguio), T4 ok, T5 ok (platinas) |
| seq | leva seq (2026-11-19). Só clipe (modelo e largura dos braços iguais): a mão de apoio é resolvida sobre a arma nos golpes de duas mãos (hand_unit._hold: IK de dois ossos no esqueleto da própria unidade, alvo preso ao antebraço da arma). shoot_2h PASS; pior desvio 0,76 | comparação cega: claramente melhor (antes a mão esquerda subia e ficava solta) |
