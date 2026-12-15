# AI 3D + UniRig + Autonomous Skeleton Repair Pipeline

Game-agnostic pipeline for turning text prompts into rigged, animated 3D models (`.glb`) and optional multi-pass orthographic sprite sheets (`albedo` + camera-space `normal` + world-Z `height`).

Full architecture, failure taxonomy, and autonomous skeleton repair guide: **[`docs/AI-RIG-PIPELINE.md`](../../docs/AI-RIG-PIPELINE.md)**.

## Stages

| Script | Stage | Input -> Output |
|---|---|---|
| `concept_flux.py` | 1. Concept Art | `spec.json` -> 832px `#FFFFFF` concepts + `CONCEPTS_SHEET.png` |
| `mesh_trellis2.py` | 2. Image-to-3D | `<id>.png` -> textured remeshed `<id>.glb` (TRELLIS.2) |
| `rig_unirig.py` | 3. Auto-Skeleton | `<id>.glb` -> multi-seed `<id>_skel_s{1,2,3}.fbx` (UniRig) |
| `retarget_unirig.py` | 4. Blender Retarget + Bake | `<id>.glb` + `<id>_skel.fbx` -> world-space clips, `albedo/normal/height` passes, `<id>_rigged.glb` |
| `skel_gate.py` | 4a. Skeleton Gate | `gate.json` -> `PASS/FAIL` + front/side bone overlay PNG |
| `anim_gate.py` | 4b. Animation Gate | rendered frames + `anim_3d.json` -> biomechanics `PASS/FAIL` |
| `auto_repair_skel.py` | 4c. Autonomous Repair | tries seeds `s1..s3` + archetype escalation (`biped -> pillar`), writes `repair_report.json` |
| `export_spritesheet.py` | 5. Sprite Sheet Export | rigged model -> 8-dir `albedo`, `.normal.png`, `.height.png`, `manifest.json` |
| `shelf_pack.py` | 5b. Packing & Value Grade | tight alpha-crop shelf packer + optional Dota 2 vertical value/highlight grade |
| `agent_audit.py` | 6. High-Res Vision Audit | 512px `REVIEW_BOARD_*.png` + `--art-doc` -> `ART_AUDIT_REPORT.md` |

## Minimal Example

```bash
# 1. Generate concepts on solid #FFFFFF background
python tools/ai_rig_pipeline/concept_flux.py --spec units.json --outdir out/concepts

# 2. Reconstruct 3D GLBs (TRELLIS.2, loads model once, frees VRAM between units)
python tools/ai_rig_pipeline/mesh_trellis2.py --spec units.json --concepts out/concepts --outdir out/meshes

# 3. Generate multi-seed skeletons (UniRig s1, s2, s3)
python tools/ai_rig_pipeline/rig_unirig.py --spec units.json --meshes out/meshes --seeds 1,2,3

# 4. Run autonomous skeleton repair + biomechanics verification (defaults to retarget_unirig.py)
python tools/ai_rig_pipeline/auto_repair_skel.py \
  --mesh out/meshes/hero.glb \
  --skel-pattern 'out/meshes/hero_skel_s{seed}.fbx' \
  --unit hero --outdir out/repair/hero

# 5. Export generic 8-dir multi-pass sprite sheet (optional: tight shelf pack + Dota 2 value grade)
python tools/ai_rig_pipeline/export_spritesheet.py \
  --mesh out/meshes/hero.glb --skel out/meshes/hero_skel_s1.fbx \
  --unit hero --outdir out/sprites/hero \
  --shelf-pack --dota-grade

# 6. Audit 512px boards against your own art direction doc
python tools/ai_rig_pipeline/agent_audit.py \
  --boards-dir out/review --art-doc docs/art-direction.md --agent claude --model opus
```
