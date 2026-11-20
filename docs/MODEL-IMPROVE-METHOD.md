# Método de melhoria dos modelos de unidade (câmera de partida)

Como levar um modelo feito à mão (`tools/blender/units/<id>.py`) da "sheet bonita" para "lê na partida". Vale para as
14 raças, builders, invocadas e perks. Fonte das mudanças por unidade: `castle_fight/reports/model-review-final-2026-11-18.md`
(tabela por modelo, pares confundíveis e decisões do usuário no fim) e a rubrica `castle_fight/docs/model-review-rubric.md`.

## O que a partida mostrou (por isso o método é este)

| Achado | Consequência no modelo |
|---|---|
| Um bípede comum tem ~22 pixels de jogo de altura (~30 px a 720p) | peça com menos de 0,09 u (9% da altura de uma unidade de 1,0 u; ~0,24 m num bípede de 2,7 m) some: engrossar ou tirar |
| A essa escala cor separa mais que forma | paleta antes de malha; um matiz ou valor próprio na maior superfície vista de cima |
| Disco de time azul/vermelho saturado, mais largo que a unidade, embaixo dela | corpo fora do azul e do vermelho vivos; pés e acentos baixos não existem |
| Peça longa na horizontal lê, na vertical some | arma à frente ou no ombro, com 3 pixels de jogo de espessura ou mais |
| 120 bípedes dividem um idle e um walk; a unidade anda dois quadros depois de nascer | pose do papel no idle E no walk |
| Lendária do tamanho de uma T1 não se destaca | peça de topo (halo, crista, estandarte) e acento próprio |
| Preto chapado vira buraco na sombra | carvão, vinho, petróleo no lugar do preto |
| Um cajado VERTICAL projeta uma diagonal longa na câmera de partida; inclinado para a frente ele encurta e o pano funde no tronco (o00G, comparação cega, 2026-11-20) | antes de inclinar um cajado ou estandarte, tirar a foto em jogo; para ler mais, cajado mais alto e pano maior, ainda na vertical |

## Regras do usuário (obrigatórias)

- Nenhum gerador image-to-3D (Tripo etc.). Só script Blender.
- Humanoide armado = dieselpunk Trench Crusade (`artifacts/model-sheets/prompts/STYLE-trench-crusade.txt`). Enfeite nas
  costas pode (os cilindros de `n02T` e `o00F` ficam); tanque de combustível nas costas, não.
- Sem contorno/linha preta na textura; uma cor chapada por peça; atlas de paleta 64x64 por unidade.
- Acento saturado sempre legível. Locomoção visível (pernas, rodas, asas). Olhos só quando o concept mostra.
- Twins são crianças (pequenas); Brewmaster mantém o chapéu; Dragon Turtle mantém o casco bordô; `n03C` ganha modelo próprio.
- Trabalho de modelo verifica com a suíte do Blender + ruff aqui; nunca `make check` no jogo.
- Jogo só com janela escondida (`castle_fight/tools/model_race_shots.sh` faz isso; nunca rodar o binário à mão sem
  `CF_HIDE_WINDOW=1`, nem para `--help`), um processo por vez, nunca `pkill`.
- Nunca apagar builds antigos nem folhas de contato. Sem push, sem amend, sem linhas de coautoria no commit.

## Montagem (uma vez)

```sh
# jogo: worktree própria, nunca o checkout principal
git -C castle_fight worktree add ../castle_fight-models -b models-improve-all main
cd castle_fight-models && make worktree-assets            # liga assets/models do principal, um link por arquivo
mkdir -p build && cp ../castle_fight/build/castle_fight build/ && cp -R ../castle_fight/build/assets build/assets
ln -sfn "$PWD/assets/models" build/assets/models      # SEM isto o binário copiado lê os modelos do checkout principal

# pipeline: worktree própria, saída própria (as sheets antigas ficam intactas em lowpoly-pipeline/output/hand)
git -C lowpoly-pipeline worktree add ../lowpoly-pipeline-models -b models-improve-all main
cd lowpoly-pipeline-models && mkdir -p ../lowpoly-pipeline-models-out
ln -sfn "$PWD/../lowpoly-pipeline/output/refs" ../lowpoly-pipeline-models-out/refs
CF_PIPELINE_OUT="$PWD/../lowpoly-pipeline-models-out" make link CF_GAME="$PWD/../castle_fight-models"
```

O binário procura `assets/models/` ao lado do executável e, se não achar, no caminho absoluto de quem o compilou
(`CF_ASSET_DIR` = checkout principal), nunca no diretório atual. Sem o link acima a foto "depois" sai igual à "antes".
Confira sempre uma mudança óbvia de cor na primeira foto de cada raça.

Cuidado que já custou caro: numa worktree do jogo, `assets/models/*` são links para o checkout principal. Quem escreve
por cima de um link escreve no principal. `hand_review.sh` e `models_improve_install.py` apagam o link antes de gravar;
qualquer script novo tem de fazer o mesmo. E não só os ids instalados: `fetch_models.mjs` prepara de novo QUALQUER linha
cujo carimbo (`<id>.glb.sha256`) difere da tabela da worktree; quando o principal anda (prédios novos no `main`), a
worktree mais velha regravava 42 prédios velhos através dos links (2026-11-19, consertado com `fetch_models.mjs` no
principal). O instalador agora apaga antes os links de toda linha com carimbo diferente (`unlink_stale`). Conferir
depois de cada instalação: `find <principal>/assets/models -newer <carimbo de antes> -type f` vazio.

## Papéis: a pose vale no idle e no walk

`rig_motions.ROLES`: `idle_<papel>` / `walk_<papel>` são o idle e o walk da família com os braços que carregam a pose
**parados no descanso do próprio modelo** e o tronco inclinado. Pernas, raiz e cabeça seguem a família. Logo:

- **o modelo é feito NA POSE do papel**: braços, mãos e arma onde ficam parados e andando; os ossos `arm.*`/`forearm.*`
  vão para lá por `joints`. O que a sheet mostra no descanso é o que a partida mostra.
- os ataques continuam chaveados na arma (`rig_strike`, pelo grip medido na malha); se a medida errar, o script da
  unidade diz: `H.build(..., hand="L:0,1.5,0.8")` (palavras de `data/hand_grip.tsv`).
- só famílias com braços (`PROC_ARMS`: biped, naga, centaur, wraith, harpy). As outras ficam no idle/walk da família.

| Papel | Pose a modelar | Clipe |
|---|---|---|
| `fwd` | arma nivelada à frente nas duas mãos, passando do corpo (fuzil, besta, baioneta em guarda baixa) | dois braços parados, tronco 4 graus |
| `shoulder` | lâmina ou martelo apoiado no ombro, apontando para trás e para cima | braço da arma parado, o outro balança |
| `shield` | escudo à frente do corpo, arma baixa atrás dele | dois braços parados, tronco 6 graus |
| `caster` | cajado inclinado à frente numa mão (sem mão livre erguida) | braço do cajado parado |
| `brute` | punhos pendendo à frente dos joelhos, ombros largos | tronco 16 graus, braços com 35% do balanço |
| `stealth` | lâmina à frente, sem agachar | dois braços parados, tronco 12 graus |

Quem recebe qual: coluna "Idle" da revisão final; `python3.14 tools/make_briefs.py --race <Raça> --roles` imprime as
colunas `idle`/`walk` para `data/unit_anim.tsv` (quem edita a tabela é só o coordenador, nunca dois agentes ao mesmo tempo).

## Por modelo: BRIEF, TASK, iterar, revisor cego

`python3.14 tools/make_briefs.py --race <Raça>` cria `briefs/<id>/BRIEF.md` (dimensões na escala de partida, rig, papel,
mudanças pedidas, par confundível; o builder preenche peça de identidade, slots da paleta, pose, locomoção) e
`briefs/<id>/TASK.md` (fases e registro das iterações).

Ordem das fases, no máximo 5 iterações:

1. **Silhueta primeiro**, em preto no branco: frente, lado e câmera de partida (linha 1 do `review.png`). Anti-caixa:
   ombro > cintura > quadril; cunhas, trapézios e chanfros no lugar de caixas (`H.frustum` com `ra` diferente de `rb`);
   cabeça ou capacete nunca caixa nem cilindro puro; pernas um pouco mais longas; ombro sem 90 graus; mais peça em cima
   que embaixo.
2. **Cor**: primário / secundário / terciário, topo claro, pés escuros, um acento saturado no alto, corpo fora do azul
   e do vermelho de time, nada de preto chapado.
3. **Escala de partida**: linhas 3 e 4 do `review.png` (22 pixels de jogo, sobre pedra, grama e os dois discos de time).
   O que não aparece ali sai ou engrossa.
4. **Clipes e malha**: `clips.png`, `attack_gate.py`, `mesh_lint.py`.
5. **Revisor cego** aprova ou lista correções.

```sh
# uma iteração (~35 s): GLB + sheet.png (com o perfil na câmera de partida) + review.png + clips.png
HAND_SET=0 UNIT_HEIGHT=<u do brief> tools/blender/hand_review.sh <id> <família>
#   -> artifacts/model-sheets/hand/<id>/{model.glb,sheet.png,review.png,clips.png,overlay.png,silhouette.txt}
blender -b -P tools/blender/attack_gate.py -- artifacts/model-sheets/hand/<id>/model.glb /tmp/<id>-attack.json <ataque>
#   <ataque> = a coluna attack da unidade em data/unit_anim.tsv (ex.: shoot_2h, stab_2h+slice_2h): sem ela um tiro é
#   julgado como golpe corpo a corpo e reprova; um giro (spin_2h) é julgado pela varredura (>= 240 graus nivelados em
#   volta da raiz, arma a >= 0,3 H do eixo), não pela pose final: vale também no papel `shoulder`
python3.14 tools/blender/mesh_lint.py artifacts/model-sheets/hand/<id>/model.glb
```

O IoU contra a sheet de concept (`silhouette.txt`, regra A9) é só informativo aqui: o concept mostra a pose antiga.
No máximo 3 Blender ao mesmo tempo na máquina (um por builder).

### Tamanho na tela

O jogo escala o modelo para `max(altura, 0,8 largura, 0,8 profundidade)` da caixa de descanso = altura da unidade x
`scale`. Fuzil nivelado, halo ou estandarte mudam a caixa e encolheriam (ou inflariam) o corpo.
`models_improve_install.py` recalcula `scale` para um metro de modelo continuar do mesmo tamanho na tela. Prefira
manter `0,8 x profundidade <= altura`. A pegada de colisão (`data/unit_collision.tsv` do jogo) segue a caixa: o
instalador imprime a pegada antes e depois; quem decide regerar a tabela é o coordenador.

### Em cima do disco

O jogo põe o MEIO DA CAIXA de descanso do modelo, não a raiz, na posição da unidade (`NormalizeModel`). Arma muito à
frente empurra o corpo para trás do disco de time. `hand_review.sh` imprime `off disc <u>` e marca `OVER` acima de
0,20 u: equilibre a arma em volta do corpo (coronha ou cabo para trás, arma mais curta). O `review.png` desenha o disco
onde o jogo o põe. O conserto de verdade é no jogo (centrar pela raiz): decisão do usuário, fora deste trabalho.

### Prompt do revisor cego

Subagente novo a cada revisão, só com a imagem e o trecho do brief. Não recebe o script, o nome da unidade nas imagens
nem as revisões anteriores.

```
Você é um revisor cego de modelos low-poly de um RTS visto de cima (câmera a 56 graus; a unidade tem ~22 pixels de jogo
de altura; embaixo dela há um disco azul ou vermelho do time). Você só pode ler UMA imagem: <caminho>/review.png.
Não leia mais nenhum arquivo, não rode comandos.
Linha 1: silhuetas em preto (frente, lado, câmera de partida 3/4, perfil na câmera de partida parado e andando).
Linha 2: cor na câmera de partida (perfil parado e andando, frente, perfil do OUTRO lado) e frente ao nível do olho.
Linha 3: escala de partida ampliada, sobre pedra, grama, praça e os discos de time; os ladrilhos vermelhos mostram o
outro lado da unidade (um time mostra o lado direito, o outro o esquerdo). O disco fica onde o jogo o põe.
Linha 4: tamanho real a 720p. Arma cortada na borda de um ladrilho não é defeito.

Passo 1, ANTES de ler o brief abaixo: olhando só as linhas 3 e 4, diga em uma frase o que a unidade parece ser
(corpo a corpo, tiro, conjurador, bruto, máquina, bicho) e para onde ela olha.

Passo 2, com o brief: <papel, peça de identidade, paleta e pose do BRIEF.md; par confundível se houver>.
Dê PASS ou FAIL a cada item, com a célula da imagem que prova (ex.: "3b"):
R1 Silhueta e orientação: em 1c/1d dá para dizer para onde ela olha; não é disco nem coluna simétrica.
R2 Pose do papel no idle E no walk: 1d e 1e (e 2a e 2b) mostram a mesma pose de braços e arma.
R3 Arma ou peça de identidade: sai do vulto do corpo e tem 3 pixels ou mais de espessura na linha 3.
R4 Valor: topo claro, pés escuros, 3 a 5 blocos de valor; sem preto chapado nem branco puro em área grande.
R5 Cor de time livre: o corpo não some sobre o disco azul (3b) nem sobre o vermelho (3c), nem na grama ou na pedra,
   e está em cima do disco (não na borda dele, com a arma no meio).
R6 Acento: um ponto saturado no alto do corpo que ainda aparece na linha 3.
R7 Anti-caixa: em 1a/1b não há cabeça em caixa ou cilindro puro, nem ombro em 90 graus; o tronco afina.
R8 Brief: a peça de identidade do brief é reconhecível na linha 3 DOS DOIS LADOS (3b e 3c), e o seu palpite do
   passo 1 bate com o papel.
VEREDITO: PASS se R1, R2, R3 e R5 passam e no máximo um dos outros falha; senão FAIL.
Para cada FAIL, uma correção concreta (qual peça engrossar, mover, clarear, trocar de cor). Sem pedidos de polimento.
```

### Prompt do builder (o coordenador manda só os ids e as decisões do usuário; o resto é isto)

1. Ler este documento inteiro (com Read, não `cat`), depois, por unidade: `briefs/<id>/BRIEF.md`, `briefs/<id>/TASK.md`,
   `tools/blender/units/<id>.py` e o antes em `artifacts/model-sheets/hand/<id>/review-before.png`. Estilo de script já
   aprovado: `units/hfoo.py` (fwd), `h03A.py` (shield), `u005.py` (caster), `n00L.py` (brute), `h03B.py` (rider),
   `e00B.py` (sem papel). A linha do par confundível vale para as duas pontas: ler o brief da outra.
2. Preencher "A preencher" do BRIEF antes de modelar; iterar pelas fases do TASK; cada iteração vira uma linha do
   "Registro" do TASK.md: o que mudou; `off disc`; `attack_gate` por ataque; tris | veredito do revisor.
3. Só o script da unidade muda (`H.build(..., hand=...)` se o grip errar). Nada de ferramenta compartilhada, nada na
   worktree do jogo nem nos checkouts principais, nada de `unit_anim.tsv`/`models.tsv`, nada de instalar, commit ou
   rodar o jogo. Um Blender por vez (comandos em sequência, nunca em background). Temporários no scratchpad.
4. Revisor cego: um subagente NOVO por revisão (modelo `sonnet`), com o prompt acima e o Passo 2 tirado do BRIEF.
   No máximo 4 revisões por unidade; se a 4a falhar, fica a melhor versão construída e o registro diz "não aprovada".
5. A decisão do usuário vale sobre o brief gerado (ex.: chapéu do Brewmaster fica; cilindros de `n02T`/`o00F` ficam;
   casco bordô de `n007` fica; Twins pequenos; lendária ganha peça de topo e acento, nunca altura).
6. Retorno: uma linha por id, `<id> | iterações N | revisor PASS/FAIL (itens) | gate <ataque>: PASS/FAIL | off disc X |
   tris T | ícone a refazer: sim/não | nota`. Ícone a refazer = a cor de topo ou a peça de identidade mudou a ponto de
   o ícone atual não bater.
7. Detalhes que já custaram uma rodada: a linha do Registro começa com `| <número> |`; sem `refs/<id>/sheet.jpg` o
   `hand_review.sh` aborta: `SHEET_ID=<id da sheet mais próxima>`; gate que reprova: reconstruir o script do HEAD no
   scratchpad e dizer se já reprovava (só a regressão se conserta); `mesh_lint`: degenerate/flipped/boundary_edges = 0;
   o último `model.glb` de cada id é o da versão final do script; o `root` dos clipes da família `mounted` reprova em
   todos os cavaleiros (não é do modelo); ruff RUF100 no `# noqa: E402` vem de todos os scripts, o portão é o C901.

### Variante B (experimento: modelar rico e decimar)

`H.build(..., decimate=<razão>)` colapsa cada peça com mais de 12 faces antes da junção. O script da variante fica em
`tools/blender/variants/<id>_b.py` e roda com
`UNIT_SCRIPT=tools/blender/variants/<id>_b.py OUT_ID=<id>_b tools/blender/hand_review.sh <id> <família>`.
Resultado do piloto: seção "Piloto Human" abaixo.

## Por raça: instalar, fotografar, registrar

```sh
# 1. antes de mexer: fotos escondidas da raça
cd castle_fight-models && tools/model_race_shots.sh <raça> artifacts/review/models-improve/<raça>/before
# 2. colunas idle/walk em data/unit_anim.tsv (make_briefs --roles), builders nos ids da raça, revisores cegos
# 3. instalar (um por vez; reescreve data/models.tsv): GLB, sha, clipes, scale, assign_model_clips, fetch_models
cd lowpoly-pipeline-models && python3.14 tools/models_improve_install.py --game ../castle_fight-models <ids...>
# 4. depois: as mesmas fotos, e a folha de contato antes/depois
cd castle_fight-models && tools/model_race_shots.sh <raça> artifacts/review/models-improve/<raça>/after
# 5. portões: aqui `make test` e `make lint`; no jogo `make model-clips-check catalog-check collision-check`
# 6. uma linha em castle_fight-models/tasks/models-improve-progress.md e um commit por raça em cada repositório
```

Divisão de trabalho que funcionou: um coordenador (briefs, `unit_anim.tsv`, instalação, fotos, commits) e até 3
builders em paralelo, cada um com ids disjuntos, um Blender por vez, e um revisor cego novo por revisão.

## Piloto Human (2026-11-19)

13 unidades (as 12 de Human + `n00L` como bruto do experimento), 3 builders em paralelo, um revisor cego novo por rodada.

- **Revisor cego:** 13 de 13 aprovadas; 1 a 3 iterações por unidade (média 1,8). Itens que mais reprovaram na primeira
  rodada: R3 (arma fina: 1 a 2 pixels) e R1/R8 (peça de identidade que não se reconhece).
- **Tempo:** 4 a 15 minutos por unidade (média ~9), mais ~5 do coordenador por lote (instalar, fotos, commit).
- **A (cunhas) x B (rico + decimar), julgado por revisores pareados sem saber qual é qual:**

| Unidade | tris A / B | escala de partida (linhas 3 e 4) | silhueta de perto | preferência |
|---|---|---|---|---|
| `hrif` (atirador) | 704 / 708 (razão 0,30) | empate nas duas rodadas | A nas duas | A 2 x 0 |
| `n00L` (bruto) | 1100 / 1112 (razão 0,40) | empate nas duas rodadas | 1 x 1 | 1 x 1 (os dois escolheram o "X": viés de posição) |

  **Vale o método A.** Na escala de partida ninguém distingue as duas; de perto a decimação deixa facetas miúdas, boca
  de cano arredondada e contorno serrilhado, e custa calibrar a razão por unidade (em degraus; peça curta vira lasca;
  `decimate` só corta peça com mais de 12 faces; `H.soft` + `decimate` não foi testado). `decimate=` fica como opção.
- **O que aprendemos e já está no método:** arma longa demais lê como bazuca (o `h05C` passou de `0,8 x profundidade <=
  altura`); o perfil do `review.png` mostra só o lado direito e na partida um time mostra o esquerdo: peça de
  identidade no centro, no topo ou à frente, nunca só de um lado; `attack_gate.py` precisa do nome do ataque; cavaleiro
  usa o papel `rider`.
- **Limites conhecidos:** no `shoot_2h` o braço de apoio sobe acima da cabeça por 2 ou 3 quadros (o segundo punho é
  posto atrás da mão principal, e nos modelos em pose a mão principal é a de trás); entre o idle do papel e o início de
  um ataque há um salto de pose; `death` e `spell` partem do braço dobrado. Nada disso aparece a 22 pixels.
