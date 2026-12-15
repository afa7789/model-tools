# Pipeline AI 3D + UniRig + Correção Autônoma de Skeletons

Guia reproduzível para transformar prompts de personagem/criatura em modelos 3D texturizados, riggados, animados (`.glb`) e — opcionalmente — sprite sheets ortográficos multi-passe (`albedo` + `normal` + `height`).

Este pipeline é **independente de jogo**: estilos específicos de shader, paleta fechada ou regras de um jogo ficam no repositório do jogo. Aqui fica o motor geral de geração, rigging, reparo autônomo de esqueleto e exportação.

---

## Visão geral do fluxo

```
spec.json (prompts)
   │
   ▼  Stage 1 — concept_flux.py (FLUX.3 Klein / qualquer gerador 2D)
concept.png (832px, fundo #FFFFFF puro, pose A-pose / 3/4 limpa, sem chão/sombra)
   │
   ▼  Stage 2 — mesh_trellis2.py (TRELLIS.2 -> o_voxel remesh + textura 1024px)
unit.glb (malha fechada ~60k faces + textura PBR)
   │
   ▼  Stage 3 — rig_unirig.py (UniRig seeds s1, s2, s3)
unit_skel_s{1,2,3}.fbx
   │
   ▼  Stage 4 — auto_repair_skel.py (skel_gate + anim_gate + reparo autônomo)
unit_rigged.glb (validado: 0 vértices soltos, pés no chão, marcha alternada)
   │
   ▼  Stage 5 (opcional 2D/iso) — export_spritesheet.py + shelf_pack.py
unit.png + unit.normal.png + unit.height.png + unit_manifest.json
   │
   ▼  Stage 6 — agent_audit.py (auditoria visual 512px contra art-direction.md)
ART_AUDIT_REPORT.md (PASS / MINOR_FIX / REDO por unidade)
```

---

## Pré-requisitos e separação Local vs GPU remota

Você pode rodar tudo na mesma máquina Linux com GPU (24 GB VRAM recomendado, ex.: TITAN RTX / RTX 3090 / 4090) ou separar:
- **Máquina de desenvolvimento (Mac/laptop):** orquestração, revisão visual, edição de prompts e integração no jogo (~0% CPU pesada).
- **Máquina de IA remota (Linux + GPU via SSH/Tailscale):** FLUX.3, TRELLIS.2, UniRig e Blender headless (`blender -b`).

**Regras críticas de estabilidade na GPU:**
1. **Nunca rodar FLUX/TRELLIS.2 e Blender EGL ao mesmo tempo** na mesma GPU (causa OOM silencioso ou crash de contexto EGL). Rode em estágios sequenciais (`flux` → `trellis` → `unirig` → `blender`).
2. **Carregar o modelo uma única vez por lote** (`concept_flux.py` e `mesh_trellis2.py` carregam os pesos uma vez e executam `gc.collect()` + `torch.cuda.empty_cache()` entre cada unidade para evitar CuMesh OOM).
3. **GPUs Turing (RTX 20xx / TITAN RTX):** exigir `ATTN_BACKEND=xformers` e `SPARSE_ATTN_BACKEND=xformers` no TRELLIS.2 (já configurado em `mesh_trellis2.py`).
4. **Fundo branco puro `#FFFFFF` sem chão e sem sombra projetada** no concept 2D: fundo colorido ou sombra no chão faz o TRELLIS.2 reconstruir placas pretas ou halos acoplados aos pés do modelo.

---

## Loop autônomo para arrumar skeletons (UniRig + Agentes de IA)

Geradores automáticos de esqueleto (como UniRig) acertam ~70–80% dos casos de primeira, mas **quebram de formas previsíveis** em silhuetas complexas (mantos longos, montarias, caudas, armas acopladas, asas, quadrúpedes). O segredo para não ficar arrumando osso na mão é combinar **gates determinísticos binários** + **reparos geométricos automáticos** + **agente de código com visão olhando os overlays de juntas**.

### 1. Os 7 defeitos reais mais comuns do UniRig (e a cura determinística)

| # | Defeito que aparece no UniRig | Sintoma visual | Cura determinística no script Blender |
|---|---|---|---|
| 1 | **Roll / eixo local aleatório por osso** | Dobrar em `X` local gira um braço pra frente e o outro pra trás ou pro lado ("braço quebrado"). | **Nunca animar em Euler local.** Aplicar rotações em espaço de mundo (`world_turn` / `aim_bone_world` via `arm.matrix_world.to_3x3().inverted() @ R_world @ m3`). Imune a roll e espelhamento. |
| 2 | **Ilhas soltas / fragmentos flutuantes** | Pedaços de capa ou pó flutuando fora da malha; bounding box errado. | `sanitize_mesh()`: solda vértices próximos, mantém a ilha principal (+ ilhas significativas > 1% dos vértices) e descarta lixo antes de alinhar o esqueleto. |
| 3 | **Vértices sem peso ou cabeça deformando ("derretendo")** | Focinho ou capacete estica junto com o ombro; pontas ficam presas na origem. | Pós-binding: verificar `UNWEIGHTED_VERTS == 0` (atribuir órfãos ao osso mais próximo) e aplicar `HEAD_RIGID` (travar 100% dos vértices da cabeça rígidos no osso `HEAD`). |
| 4 | **Cauda ausente no esqueleto (bípedes com rabo / monstros)** | Coxas puxam a cauda em formato de "V" durante `run` e `walk`. | `synthesize_missing_tail()`: detecta vértices traseiros sem osso de cauda, cria cadeia real `tail_0..tail_2` no Edit Mode e isola estritamente a faixa central (`abs(dx) < 0.12`, `y > pelvis_y + 0.28`) para não puxar as panturrilhas. |
| 5 | **Pernas fundidas em manto longo ou cavaleiro montado** | UniRig coloca 1 coluna de ossos no meio do vestido ou falha o mapeamento de 4 patas na montaria. | **Escalonamento de arquétipo:** quando `biped` falha no `skel_gate`/`anim_gate`, o orquestrador cai automaticamente para `pillar` (deslizamento de manto/montaria) ou `floating` (levitação para espectros/elementais). |
| 6 | **Seed ruim do UniRig (ombro trocado ou perna cruzada)** | Ossos cruzam fora do volume da malha ou um braço não separa do tronco. | Gerar 3 seeds (`rig_unirig.py --seeds 1,2,3`). `auto_repair_skel.py` testa `s1` → `s2` → `s3` automaticamente e fica com a primeira que passa em todos os gates. |
| 7 | **Pés afundando ou flutuando durante o ciclo** | Personagem afunda no piso no `walk`/`run` ou sobe na tela no `attack`. | `lift_to_floor()` por frame: mede `min_z` da malha avaliada pelo depsgraph após a pose e translada `PELVIS` em `Z` para cravar o pé de apoio exatamente em `FLOOR_Z`. |

### 2. Arquitetura do loop autônomo (sem intervenção humana)

```
                  ┌─────────────────────────────────────────────┐
                  │         auto_repair_skel.py (loop)          │
                  └──────────────────────┬──────────────────────┘
                                         │
         1. Testa seeds UniRig (s1 -> s2 -> s3) + arquétipos (biped -> pillar)
                                         │
                                         ▼
         2. Blender roda probe rápido (walk 8f, OVERLAY=1, GATE_JSON, ANIM_3D_JSON)
                                         │
                  ┌──────────────────────┴──────────────────────┐
                  ▼                                             ▼
          skel_gate.py                                   anim_gate.py
    - Topo da cabeça na faixa [-15%H, +5%H]       - Passada alternada (corr < -0.65)
    - Nenhum osso abaixo do chão (-3%H)           - Simetria L/R (diff <= 5%H)
    - Juntas contidas na fatia X/Y da malha       - Sem "frog-squat" (joelho <= 1.35x quadril)
    - Gera skel_gate.png (frente + lado)          - Pés no chão (drift 3D <= 3%H)
                                                  - Mãos afastadas do eixo central
                  └──────────────────────┬──────────────────────┘
                                         │
                    ┌──────── PASS ──────┴────── FAIL (esgotou seeds) ────────┐
                    ▼                                                          ▼
             Segue para export                                  Aciona Agente de Código
         (GLB final + sprite sheet)                        Envia: skel_gate.png + overlay_fNN.png
                                                           + repair_report.json + anim_3d.json
                                                           Agente ajusta mapeamento/pose no script,
                                                           re-roda o gate e só aprova com EXIT 0.
```

### 3. Como instruir um agente (Claude Code / Codex / AGY) no modo autônomo

Quando `auto_repair_skel.py` retorna `NEEDS_AGENT_FIX` (exit code 1), ele grava tudo que um agente precisa em `<outdir>/repair_report.json`, `skel_gate.png` (malha cinza + esqueleto verde em frente e perfil) e os frames com juntas projetadas.

O prompt ideal para dar autonomia total ao agente (sem ele ficar te perguntando "próximo passo?"):

```text
Você está no loop autônomo de correção de skeleton do model-tools.
Inspecione `repair_report.json` e abra `skel_gate.png` + os frames com overlay de juntas.
Regra:
1. Diagnostique a causa raiz (mapeamento de osso, roll, ilha solta, falta de cauda, arquétipo errado ou peso na cabeça).
2. Aplique a correção cirúrgica no script de retargeting (nunca remendo por frame específico).
3. Rode `auto_repair_skel.py` novamente.
4. Repita até `skel_gate.py` E `anim_gate.py` saírem com código 0 E a inspeção visual do render 512px confirmar zero deformação.
5. Só pare quando passar em todos os gates ou se o defeito for do concept 2D (nesse caso reporte exatamente o ajuste de prompt).
```

---

## Renderização de Sprites (genérica, sem estilo preso a um jogo)

A parte geral de render de sprites **fica aqui** em `tools/ai_rig_pipeline/export_spritesheet.py` e `tools/ai_rig_pipeline/shelf_pack.py`. O que é específico de estética de um jogo (ex.: shader toon/pixel customizado, paleta fechada OKLCH, tabela de unidades do jogo) fica no repo do jogo.

O exportador genérico entrega **3 atlas perfeitamente alinhados pixel a pixel** + manifesto JSON:
1. **`<unit>.png` (Albedo):** render ortográfico limpo (Workbench FLAT TEXTURE, 8 direções a cada 45°, elevação configurável — ex.: 55° isométrico).
2. **`<unit>.normal.png` (Normal em espaço de câmera):** permite iluminação dinâmica em tempo real em motores 2D (tochas, sol, lua, rim light) sobre sprites pré-renderizados.
3. **`<unit>.height.png` (Mapa de altura World-Z):** codifica a altura real acima do chão (`0..8m -> 0..1`) para sombras projetadas por ray-march no terreno.
4. **Compactação por prateleiras (`--shelf-pack` via `shelf_pack.py`):** recorta cada frame na bounding box opaca (+ 2px de margem) e empacota em atlas ≤ 4096px de largura, reduzindo uso de VRAM em 4–6× e mantendo `.normal.png` e `.height.png` alinhados crop a crop.
5. **Gradiente de leitura top-down opcional (`--dota-grade`):** aplica o princípio do *Valve Dota 2 Character Art Guide* diretamente sobre os mapas 3D já assados (`height` + `normal`): pés mais escuros/aterrados (`0.80×`), ombros/cabeça/arma mais claros (`1.24×`) com leve highlight zenital e foco de saturação no torso superior — sem re-render e sem flicker entre frames.

---

## Auditoria visual em alta resolução (512px)

Sprites em 64–128px escondem defeitos graves (anacronismos de roupa, cabeça chibi, UV rasgada, ataque idêntico ao idle). Antes de aprovar um lote:
1. Renderize 3 vistas em **512×512** (`ISO 45° Idle / Perfil 90° / Ataque ISO 45°`) agrupadas em pranchas `REVIEW_BOARD_NN.png` (4 unidades por prancha).
2. Rode `agent_audit.py --boards-dir <dir> --art-doc <seu-guia-de-arte.md> --agent claude --model opus` para gerar um relatório objetivo com notas `1–5` e veredicto `PASS` / `MINOR_FIX` / `REDO` por unidade.
