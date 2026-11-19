# TASK h016

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/h016.py`, a sheet atual (`artifacts/model-sheets/hand/h016/sheet.png` do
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
| 1 | cabeça e pescoço do grifo de lilás para branco-dourado; pontas do garfo 1,5x, gordas, em ciano vivo + centelha ciano entre elas (topo do garfo na mesma altura); bota em carvão. Asas intocadas. attack_gate: thrust 0,19 < 0,5, igual ao modelo anterior (não vem desta mudança) | PASS (só R8 falha: piloto e garfo têm 1-2 px; a unidade lê 'bicho alado', as asas carregam a identidade) |
| 2 | só reconstruído com o papel `rider`: o garfo fica erguido acima do piloto no idle e no walk (agora na vertical do descanso; o ciano aparece também no perfil pairando). attack_gate mount_cast: FAIL thrust 0,19 < 0,5 (como antes) | não reenviado (visual equivalente ao aprovado) |
| 3 | p3: R8: piloto 0,9 -> 1,05 (17% maior; o topo do garfo não subiu) e garfo de tempestade mais grosso e mais curto: haste de aço 0,15, pomo e bobina dourados, travessa larga, pontas e centelha em ciano com quase o dobro do diâmetro (0,28), lentes dos óculos em ciano; piloto: tronco alarga da cintura aos ombros, ombros caídos, cinto com fivela, touca em dois degraus com abas, barba em cunha, braços mais finos que antes em proporção (0,25/0,19, menos de metade do tronco) com punho e luva fechada na haste com polegar, rédeas da luva esquerda ao pescoço; grifo (só defeitos): cabeça em dois troncos (nuca cheia, crânio que afina), sobrancelhas inclinadas, cera do bico, mandíbula, penas da bochecha; ombro de asa (músculo + penas creme) ligando o tronco à raiz; asas intocadas. off disc 0,07; attack_gate mount_cast strike 0,225 H (antes 0,193) root 0,14 PASS; 2296 tris | autoavaliação: R8 melhor de frente (duas pontas ciano em 3f), mas de perfil as duas pontas se sobrepõem (travessa só em x) |
| 4 | p3: travessa do garfo na diagonal (x e z): as duas pontas ciano se separam de frente e de perfil. off disc 0,07; attack_gate mount_cast strike 0,225 H (antes 0,193) line 0,89 root 0,142 PASS (o brief esperava FAIL de thrust; o gate atual passa antes e depois); caixa 5,01 x 6,16 (antes 5,00 x 6,16); 2304 tris | autoavaliação: R1-R8 passam; R8 ainda é o mais fraco (o ciano tem 2-3 px e o piloto ~4 px em 3a/3c; a identidade continua vindo das asas); sem revisor cego nesta rodada |
| 5 | p3: pontas ciano com raio 0,36 (era 0,28), haste 0,19, bobina e travessa mais grossas, centelha menor para não fundir as pontas; topo igual, longe das asas. off disc 0,07; attack_gate mount_cast strike 0,225 H (antes 0,193) line 0,89 root 0,142 PASS; caixa 5,01 x 6,16 (antes 5,00 x 6,16); 2304 tris | autoavaliação: R1-R8 passam; R8 melhor (ciano ~3 px nos dois lados em 3a-3e), mas continua o item mais fraco: a 20 px o piloto tem ~4 px e a unidade ainda lê primeiro como bicho alado; sem revisor cego nesta rodada |
