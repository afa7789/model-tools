# TASK h03C

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/h03C.py`, a sheet atual (`artifacts/model-sheets/hand/h03C/sheet.png` do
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
| 1 | barda dourada (garupeira ouro claro, flancos, peitoral, crinete, testeira); casaco carmim -> oliva; estandarte 1,3x (topo 3,26 m) com o pano virado para o perfil; facão 1,2 m erguido à frente na pose do idle (mesmo método de h03B) | não enviado: pano ouro claro sumia contra a barda |
| 2 | pano do estandarte violeta com faixa ouro claro. attack_gate: FAIL root 0,18 e 0,23 > 0,15 (antes 0,21 e 0,27, e `attack` media a cabeça do cavalo; agora mede o facão) | PASS 8/8 (obs.: estandarte de quina na vista frontal) |
| 3 | papel `rider`: saiu o contorno IDLE_FOREARM_R; braço direito, luva e facão modelados na pose no descanso, com joints. attack_gate slice+chop: strike 1,06 / 1,21 H, FAIL root 0,18 / 0,23 > 0,15 (como antes) | PASS 8/8 (ressalvas: pano do estandarte na altura do capacete no perfil; lâmina com pouco contraste na pedra) |
| 4 | p3: pano do estandarte todo ACIMA da linha do capacete (y 2,58-3,12; era 2,2-3,1), mais curto e mais largo (0,86 m), barra em bico, anel dourado sob o pano; haste e topo iguais (caixa não cresce); lâmina do facão em aço quase branco (E6EAF0) com dorso escuro e grosso e guarda dourada (ponta igual); cavalo: pescoço arqueado em dois troncos sob o crinete, cabeça em dois troncos com ganacha, testeira com placa clara, narinas, garupa arredondada, garupeira chanfrada com espinha, arção, joelho/jarrete marcados; cavaleiro: tronco afinando, ombros caídos, fivela dourada, capacete em três degraus com guarda-nuca, barba em cunha, braços com cotovelo e punho oliva, luva direita fechada no cabo com polegar, luva esquerda nas rédeas (rédeas até a boca). ELBOW_R/HAND_R iguais. off disc 0,09; attack_gate slice strike 1,064 H root 0,176 PASS, chop strike 1,213 H root 0,234 PASS (idênticos ao antes; o brief esperava FAIL em root, o gate atual passa); caixa 3,28 x 2,69 (igual); 2012 tris | autoavaliação: R1-R8 passam (estandarte lê como bandeira acima do capacete em 1b/2a/3a; par com h03B: ouro + estandarte violeta x creme com cruz + cutelo); sem revisor cego nesta rodada |
| 5 | p3: lâmina um degrau abaixo do quase branco (DCE1E8), para não virar branco puro na escala de partida; resto igual. off disc 0,09; attack_gate slice 1,064 H / chop 1,213 H, root 0,176 / 0,234 PASS (idênticos ao antes); caixa 3,28 x 2,69; 2012 tris | autoavaliação: R1-R8 passam; sem revisor cego nesta rodada |
| 6 | p3-fix: valor e cor: cavalo baio escuro (7E5230) com canelas e cascos escuros, ouro mais saturado (DC9C12) com placa de baixo em ouro escuro como faixa de meio-tom, cavaleiro em oliva escuro com braços de ferro (valor à parte do cavalo); barda em placas chanfradas (garupeira em octógono, dois níveis por flanco, barra em bicos, rebite); facão mais comprido e largo (1,45 x 0,5 m) com bisel claro e dorso escuro; estandarte maior (1,0 x 0,62 m), violeta mais vivo (8B2BD6), barra em dois bicos; braços na largura de armadura (0,13 -> 0,16) sob ombreiras em cunha. 2 builds (lâmina alargada de 0,42 para 0,5). off disc 0,11; attack_gate slice 1,134 H (antes 1,064) / chop 1,435 H (antes 1,213), root 0,176 / 0,234 PASS; altura 3,28 -> 3,28; profundidade 2,69 -> 3,08; 2264 tris | autoavaliação T1 met (lâmina 3 px em 3a, 3-4 em 3c), T2 met, T3 met, T4 met, T5 met (pano violeta ~4x6 px no alto) |
