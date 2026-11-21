# TASK hfoo

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/hfoo.py`, a sheet atual (`artifacts/model-sheets/hand/hfoo/sheet.png` do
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
| 1 | modelo do coordenador como estava (fuzil 2,87 m, baioneta em guarda baixa); BRIEF preenchido | FAIL: R3 (lâmina ~2 px, cano escuro some na pedra), R6 (sem acento no alto), R7 (ombro em 90 graus, tronco reto) |
| 2 | fuzil encurtado para 2,3 m e engrossado ~1,5x (coronha larga, cano em aço médio, baioneta creme larga); faixa dourada no capacete; ombros em cunha, cintura mais estreita; gola azul -> cáqui. attack_gate: `attack` (stab) thrust 0,47 < 0,5 depois de encurtar (2 tentativas de pose, não resolveu); `attack2` passa | PASS 8/8 (R3, R6, R7 no limite; ressalva: a arma lê lança curta/adaga mais que fuzil) |
| 3 | p3: cotovelo esquerdo para trás do quadril (antebraço na linha do fuzil, coronha debaixo do braço): stab_2h volta a passar sem alongar a arma; fuzil recuado 5 cm (off disc 0,21 -> 0,20); fuzil com anatomia (coronha em cunha, telha de madeira, culatra + ferrolho + cano de aço por cima, braçadeira, baioneta creme igual); mãos de verdade nas duas pegas (palma por baixo, dedos por cima, polegar); braços mais finos em duas cunhas com cotovelo e punho de manga (0,33 -> 0,27 m no antebraço); tronco afina mais na cintura (0,78 -> 0,72), saia em três panos + prega atrás, manta enrolada clara nas costas, joelhos 6 cm à frente, perneira afina. off disc 0,20; stab_2h 0,47 FAIL -> 0,56 PASS; slice_2h 1,98 -> 1,97 PASS; 1348 tris | auto: R1-R8 passam (R3 igual ao antes: lâmina creme; 2e sem a mancha branca solta: mãos visíveis) |
| 4 | p3: pele das mãos mais clara (A8826F: separa da madeira), barra do casaco 6 cm mais alta (perna mais longa à vista). Caixa 2,70 x 2,34 igual; off disc 0,20; stab_2h 0,56 PASS; slice_2h 1,97 PASS; 1348 tris; mesh_lint 0/0/0; C901 ok. clips: idle/walk com as duas mãos no fuzil; nos ataques o braço de apoio sobe acima da cabeça 2 quadros (já era assim antes: limite do clipe, _second_hand) | auto: PASS 8/8; de perto ainda atarracado (é o concept), não caixote |
| 5 | p3-fix: fuzil levado 10 cm mais à frente e mais nivelado (telha e cano saem do vulto do tronco), madeira clara (B58450) e aço claro, corpo do fuzil 0,30 m, baioneta em folha de 0,40 m de largura (era cunha de 0,34 -> 0,12), faixa dourada do capacete alta e saliente (0,16 m), mochila de lona nas costas como contrapeso; cotovelo esquerdo na linha do fuzil. 1 build. Altura 2,70 igual; profundidade 2,34 -> 2,53; off disc 0,20; stab_2h 0,53 PASS (era 0,56; base 0,47 FAIL); slice_2h 1,99 PASS; 1412 tris; mesh_lint 0/0/0 | auto: T1 ok (3a-3e, 3b e 3c), T2 ok, T3 ok (infantaria atarracada), T4 ok, T5 ok (faixa dourada) |
| seq | leva seq (2026-11-19). Só clipe (modelo e largura dos braços iguais): a mão de apoio é resolvida sobre a arma nos golpes de duas mãos (hand_unit._hold: IK de dois ossos no esqueleto da própria unidade, alvo preso ao antebraço da arma). stab_2h PASS (0,53 H), slice_2h PASS (1,99 H); pior desvio da mão 1,52 antebraço (no fim da estocada o braço não alcança) | comparação cega antes x depois nas folhas de clipe: claramente melhor (antes a mão subia ao lado da cabeça) |
