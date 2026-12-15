# model-tools

Kit de pipelines para gerar modelos 3D riggados e animados (`.glb`) — e opcionalmente sprite sheets ortográficos multi-passe (`albedo` + `normal` + `height`) — operado por agentes de IA (Claude Code, Codex, AGY). Roda sozinho, sem depender de um jogo específico.

---

## Os 2 modos de criar modelos 3D

| | Modo 1 — Só LLM + Blender (Procedural) | Modo 2 — AI 3D + UniRig + Reparo Autônomo |
|---|---|---|
| **Como cria** | Agente LLM lê uma folha de concept (5 vistas) e escreve ~50 linhas de Python/Blender com peças geométricas facetadas | Prompt → FLUX.3 (concept `#FFFFFF`) → TRELLIS.2 (malha 3D + textura) → UniRig multi-seed (esqueleto) → Blender retarget + bake |
| **Rig e animação** | 28 famílias de rig prontas (`biped`, `quadruped`, `drake`, `spider`, `vehicle`...) em `tools/blender/rig_families.py` | Esqueleto automático UniRig + **loop autônomo de correção** (`skel_gate` + `anim_gate` + multi-seed + agente com visão) |
| **Revisão / loop** | Compara silhueta 5 vistas contra a folha (`hand_review.sh`, IoU + overlay) | Gates geométricos/biomecânicos + auditoria visual 512px (`agent_audit.py`) |
| **Hardware** | Só CPU (macOS / Linux), **zero GPU** | GPU 24 GB VRAM recomendada (local ou máquina Linux remota via SSH) |
| **Saída** | `model.glb` low-poly facetado com clipes | `<unit>_rigged.glb` orgânico texturizado + sprite sheets 8-dir (`albedo`, `normal`, `height`, shelf-pack) |
| **Onde fica** | `tools/blender/` + [`paper/paper.pdf`](paper/paper.pdf) | `tools/ai_rig_pipeline/` + **[`docs/AI-RIG-PIPELINE.md`](docs/AI-RIG-PIPELINE.md)** |

**Quando usar qual:**
- **Modo 1 (só LLM):** estilo low-poly geométrico limpo, orçamento mínimo de triângulos, máquinas sem GPU, prédios/veículos/peças modulares.
- **Modo 2 (AI 3D + UniRig):** criaturas orgânicas, roupas ricas, detalhes/texturas pintadas, variação rápida de arquétipos e sprites 2D com iluminação dinâmica via normal/height map.

---

## Início rápido

### Modo 1 — Só LLM + Blender (5 min, sem GPU)

```bash
git clone https://github.com/afa7789/low-poly-pipeline && cd low-poly-pipeline
scripts/link_output.sh                         # cria ./output (gerados ficam fora do git)
make test                                      # lint + testes

# Exemplo pronto (soldado hfoo a partir de examples/hfoo/sheet.jpg)
mkdir -p artifacts/model-sheets/refs/hfoo
cp examples/hfoo/sheet.jpg artifacts/model-sheets/refs/hfoo/
tools/blender/hand_review.sh hfoo biped
open artifacts/model-sheets/hand/hfoo/         # model.glb, sheet.png, clips.png, overlay.png, silhouette.txt
```

Para uma unidade nova: coloque a folha 3+2 em `artifacts/model-sheets/refs/<id>/sheet.jpg`, crie `tools/blender/units/<id>.py` (ou peça ao agente seguindo [`AGENTS.md`](AGENTS.md)) e itere com `hand_review.sh <id> <família>`.

### Modo 2 — AI 3D + UniRig + Reparo Autônomo + Sprites

Guia completo — incluindo a **seção dedicada de como montar o loop autônomo para corrigir skeletons do UniRig** — em **[`docs/AI-RIG-PIPELINE.md`](docs/AI-RIG-PIPELINE.md)**.

```bash
# 1. Concept 2D em fundo #FFFFFF puro (FLUX.3)
python tools/ai_rig_pipeline/concept_flux.py --spec units.json --outdir out/concepts

# 2. Malha 3D texturizada (TRELLIS.2)
python tools/ai_rig_pipeline/mesh_trellis2.py --spec units.json --concepts out/concepts --outdir out/meshes

# 3. Esqueletos multi-seed (UniRig s1, s2, s3)
python tools/ai_rig_pipeline/rig_unirig.py --spec units.json --meshes out/meshes --seeds 1,2,3

# 4. Loop autônomo de reparo de skeleton + biomecânica (usa retarget_unirig.py por padrão)
python tools/ai_rig_pipeline/auto_repair_skel.py \
  --mesh out/meshes/hero.glb \
  --skel-pattern 'out/meshes/hero_skel_s{seed}.fbx' \
  --unit hero --outdir out/repair/hero

# 5. (Opcional 2D/iso) Sprite sheet genérico 8 direções: albedo + normal + height + shelf-pack
python tools/ai_rig_pipeline/export_spritesheet.py \
  --mesh out/meshes/hero.glb --skel out/meshes/hero_skel_s1.fbx \
  --unit hero --outdir out/sprites/hero \
  --shelf-pack --dota-grade

# 6. Auditoria visual em 512px contra o seu guia de arte
python tools/ai_rig_pipeline/agent_audit.py \
  --boards-dir out/review --art-doc docs/art-direction.md --agent claude --model opus
```

> **Escopo do render de sprite:** o motor genérico de render ortográfico multi-passe (`albedo` + `normal` + `height` + compactação por prateleiras) fica aqui em `tools/ai_rig_pipeline/`. Shaders, paletas fechadas e regras estéticas específicas de um jogo ficam no repositório do próprio jogo.

---

## O que mais existe no repositório

| Área | Pasta / Arquivo | Para quê |
|---|---|---|
| **Modo 1 (Procedural LLM)** | `tools/blender/` | `hand_unit.py`, `rig_families.py` (28 famílias), `silhouette.py`, `hand_review.sh`, 200+ exemplos em `units/` |
| **Modo 2 (AI 3D + UniRig)** | `tools/ai_rig_pipeline/`, `docs/AI-RIG-PIPELINE.md` | FLUX.3 → TRELLIS.2 → UniRig → `retarget_unirig.py` → reparo autônomo (`skel_gate`, `anim_gate`, `auto_repair_skel`) → sprites multi-passe (`export_spritesheet`, `shelf_pack`) → `agent_audit` |
| **Perfis de jogo & CLI** | `model_tools/`, `profiles/` | CLI `mt` e perfis declarativos (`castle_fight.toml`, `silvermoon.toml`: câmera, atlas, gates) |
| **Rigging, clipes & lote** | `tools/inject_clips.py`, `tools/rig_static.py`, `tools/improve_*.py`, `tools/v2/`, `tools/forma/` | Injeção de animações, rig de malha estática, fluxo de melhoria em lote e padrão geométrico V2 (`docs/GEOMETRY-STANDARD-V2.md`, `docs/MODEL-IMPROVE-METHOD.md`, `docs/wing-flap.md`) |
| **Arte 2D, ícones & UI** | `tools/icon_art/`, `tools/ui_skin/`, `tools/lore_art/`, `tools/store_art/`, `tools/end_beat_art/`, `scripts/fetch_fx_sprites.mjs` | Geradores auxiliares de folhas de ícones por IA, skin de UI, pranchas de lore/loja e sprites de FX |
| **Guias para agentes** | `AGENTS.md`, `FOR-AGENTS.md`, `artifacts/model-sheets/PIPELINE.md` | Regras, fluxo de trabalho para agentes autônomos e histórico de decisões |
| **Paper & referências** | `paper/`, `docs/references.md` | [`paper/paper.pdf`](paper/paper.pdf) (pt-BR, 55 p., 165 modelos medidos no Modo 1) e papers de referência |
| **Qualidade** | `tests/`, `Makefile` | `make test` (unitários Python + Blender + Node) e `make lint` (`ruff` C901 <= 10) |

---

## Requisitos

- **Base (Modo 1 + testes):** `blender` 4.x/5.x, `python3.14` (`numpy`, `scipy`, `Pillow`), ImageMagick (`magick`), `uvx` (lint). `pandoc` + `tectonic` só para regerar `paper/paper.pdf`.
- **GPU (Modo 2):** Linux com NVIDIA 24 GB VRAM + ambientes de FLUX.3, TRELLIS.2 e UniRig (detalhes em [`docs/AI-RIG-PIPELINE.md`](docs/AI-RIG-PIPELINE.md)).

---

## Integração opcional com `castle_fight`

`make link CF_GAME=<checkout do castle_fight>` conecta dados do jogo (`data/*.tsv`, `assets/`, textos de design) para scripts que instalam tabelas/GLBs/UI diretamente no jogo (`tools/assign_model_clips.py`, `anchor_table.py`, `cloth_table.py`, `team_table.py`, `tools/ui_skin/draw_kit.mjs`, `tools/icon_art/`, `tools/lore_art/`, `tools/store_art/`). Sem `CF_GAME`, o Modo 1 e o Modo 2 funcionam normalmente de forma independente.

Fora do git: `output/` (configurável via `CF_PIPELINE_OUT`), `pilots/` (experimentos específicos de jogos) e baseline/papers pesados (`CF_PAPER=<pasta>`).
