# TASK h02Z

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/h02Z.py`, a sheet atual (`artifacts/model-sheets/hand/h02Z/sheet.png` do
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
| 1 | Âmbar claro no lugar do laranja/vermelho, sem poça vermelha: barra em 5 gotas laranja fundo; crosta de basalto carvão-vinho nos ombros e nas costas; chama amarela 2x varrida para trás; olhos maiores; dedos e tiras finas removidos; off disc 0,02; throw PASS 0,76; mesh_lint 0/0/0; 896 tris | PASS (R8 falha: máscara e olhos não leem de perfil) |
| 2 | REFAZER (pedido do usuário 2026-11-19): corpo de chama. Reescrito sem rocha, placas nem máscara: miolo amarelo em gota, 5 línguas em cunha curva varridas para trás (laranja com pontas vermelho profundo), gotas de lava, poça vinho-carvão pequena em lobos, braços em língua com chama aberta amarela, dois olhos escuros; pesos por altura (ondula nos clipes); off disc 0,02; throw PASS 1,05; mesh_lint 0/0/0; 832 tris | PASS (8 de 8; nota: línguas laterais um pouco rígidas, poça discreta) |
| 3 | fase 3 (só as línguas): cada língua em 5 trechos de 6 lados numa curva de lambida (abre para o lado, volta, enrola para trás), ponta rombuda (0,15 m) no lugar da ponta de agulha; gotas de lava do corpo mais gordas e sem ponta (eram os pontinhos soltos). Miolo, braços, olhos e poça iguais. off disc 0,03; gate throw PASS (1,05 H); lint 0/0/0; 1184 tris, 58 peças | sem revisor (julgado pelo builder) |
| 4 | línguas grossas até perto do fim e ponta curta arredondada (a 3 deixava tubos de tampa chata, liam como dedos). off disc 0,02; gate throw PASS (1,05 H); lint 0/0/0; 1184 tris, 58 peças | sem revisor (julgado pelo builder: línguas curvas em 1b/1d e 2a/2d) |
| 5 | revisão cega r1 FAIL R7,R9 (ombros a 90 graus, braços finos com vão no ombro e punhos grandes demais): o braço nasce dentro do miolo e desce para fora a 45 graus, mais grosso (0,64 -> 0,42 m), antebraço mais grosso, chama da mão menor (0,5 m). Miolo, línguas, olhos e poça iguais. off disc 0,02; gate throw PASS (1,05 H); lint 0/0/0; 1184 tris, 58 peças | sem revisor nesta versão (julgado pelo builder: ombros caídos em 1a/2e, sem vão) |
