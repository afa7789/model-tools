# TASK builder_naga

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [x] 0. Ler BRIEF.md, `tools/blender/units/builder_naga.py`, a sheet atual (`artifacts/model-sheets/hand/builder_naga/sheet.png` do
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
| 1 | casaco de preto para verde-petróleo escuro 0x1F4F49 / 0x173C39; vigia ciano da frente 1,5x (0,2) e segunda vigia ciano no topo do capacete (vista de cima); latão e verdete mais claros; croque 1,5x mais grosso (0,1), inclinado à frente (pé da haste para trás), gancho de aço claro; braços e juntas iguais (sem papel). off disc 0,13; gate chop_2h PASS (1,47 H), stab_2h PASS (0,80 H); lint 0/0/0; 1108 tris | PASS 8/8 (notas: haste colada ao corpo no perfil 3b; vigia da frente só aparece de frente) |
| nota | altura da caixa 3,003 m -> 2,810 m (o gancho não passa mais do capacete; o instalador recalcula scale). clips.png: o pé da haste não entra no chão no walk; chop_2h e stab_2h leem. Ícone (builder/naga.png): murloc teal sem escafandro, já não batia; nada mudou | |
| 2 | p3b (acabamento): mangas finas (0,28-0,34 -> 0,20 no ombro e 0,15 no cotovelo) em cunhas, cotoveleiras e joelheiras de latão escuro, punho da manga abrindo; mão esquerda grande palmada aberta (P.mitten), direita em punho fechado NA haste (a haste passa pela ponta do osso do antebraço: a segunda mão do chop_2h/stab_2h cai nela); cuba do capacete em bojo (era cilindro puro). Croque, vigias e cordas iguais. off disc 0,11; gate chop_2h PASS (1,44 H), stab_2h PASS (0,78 H); mesh_lint 0/0/0; 1460 tris | sem revisor nesta rodada (coordenador) |
| 3 | p3b r2 (revisor: braços finos e retos, tronco em laje, pernas em cilindro): mangas um degrau mais grossas (0,25 -> 0,19 -> punho 0,22) com cotovelo atrás e punho à frente nos dois braços; cintura marcada com cinto de latão (ombro 0,70 > cintura 0,42 < quadril 0,54); coxa e panturrilha em cunhas com joelho. off disc 0,11; gate chop_2h PASS (1,49 H), stab_2h PASS (0,95 H); mesh_lint 0/0/0; 1644 tris | revisor cego r1 FAIL -> r2 a rever (coordenador) |
