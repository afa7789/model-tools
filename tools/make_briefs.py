#!/usr/bin/env python3
"""Write briefs/<id>/BRIEF.md and TASK.md for the units of a race from the game's final model review.

    python3.14 tools/make_briefs.py --race Human            # every unit of the "### Human" table
    python3.14 tools/make_briefs.py --ids n00L u007         # only these
    python3.14 tools/make_briefs.py --race Human --roles    # also print the idle/walk columns for data/unit_anim.tsv

Reads <game>/reports/model-review-final-2026-11-18.md (per-model table, confusable pairs, user decisions) and
<game>/data/unit_anim.tsv (rig family, attack, note). An existing BRIEF.md or TASK.md is never overwritten: the builder
fills the brief in (identity piece, palette slots, pose) and ticks the task's phases. docs/MODEL-IMPROVE-METHOD.md
explains the method.
"""
import argparse
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "blender"))
import game_paths  # noqa: E402

ROOT = HERE.parent
REPORT = "reports/model-review-final-2026-11-18.md"
ROLES = {"1 arma": "fwd", "2 arma": "shoulder", "3 escudo": "shield", "4 conjurador": "caster", "5 bruto": "brute",
         "6 furtivo": "stealth"}
GAME_PX, SCREEN_PX, THIN = 22, 30, 0.09


def role(cell):
    return next((name for word, name in ROLES.items() if cell.strip().startswith(word)), None)


def units(text):
    """{id: {"race", "name", "height", "seen", "role", "changes": [(change, effort, impact, verdict)]}} of the per-model tables."""
    out, race, last = {}, None, None
    for line in text.split("## Especificação por modelo", 1)[1].splitlines():
        if line.startswith("### "):
            race = line[4:].strip()
        cells = [c.strip() for c in line.split("|")[1:-1]]
        if len(cells) < 8 or cells[0] == "id" or cells[0].startswith("---"):
            continue
        if cells[0]:
            name = re.match(r"(.*?)\s*\(([\d.]+) u\)", cells[1])
            last = cells[0].strip("`")
            out[last] = {"race": race, "name": name.group(1) if name else cells[1], "height": float(name.group(2)) if name else 1.0,
                         "seen": cells[2], "role": role(cells[3]), "changes": []}
        if last and cells[4]:
            out[last]["changes"].append((cells[4], cells[5], cells[6], cells[7]))
    return out


def pairs(text, unit):
    """Rows of the confusable-pairs table that name the unit."""
    block = text.split("## Pares confundíveis", 1)[1].split("\n## ", 1)[0]
    return [line for line in block.splitlines() if f"`{unit}`" in line]


def decisions(text):
    return text.split("## Decisões do usuário (2026-11-18)", 1)[1].strip()


def anim_row(game, unit):
    lines = (game / "data/unit_anim.tsv").read_text().splitlines()
    head = lines[0].split("\t")
    return next((dict(zip(head, line.split("\t"))) for line in lines[1:] if line.split("\t")[0] == unit), {})


def brief(unit, u, anim, pair_rows):
    kept = [c for c in u["changes"] if not c[3].startswith(("cortar", "sem mudança"))]
    cut = [c for c in u["changes"] if c[3].startswith(("cortar", "sem mudança"))]
    lines = [
        f"# BRIEF {unit}: {u['name']} ({u['race']})", "",
        "## Na partida",
        f"- Altura: {u['height']:.2f} u = ~{GAME_PX * u['height']:.0f} pixels de jogo (~{SCREEN_PX * u['height']:.0f} px a 720p). "
        f"`UNIT_HEIGHT={u['height']:g}` no hand_review.sh.",
        f"- Peça com menos de {THIN} u some: no modelo isso é ~{THIN / u['height'] * 100:.0f}% da altura dele "
        f"(num bípede de 2,7 m: {THIN / u['height'] * 2.7:.2f} m). Arma e peça de identidade: 3 pixels de jogo ou mais.",
        f"- Vista na revisão: {u['seen']} (P = identificada na partida, G = não separa das irmãs, S = só sheet).",
        "- Disco de time azul ou vermelho, mais largo que a unidade, embaixo dela: pés e acentos baixos não existem.", "",
        "## Rig e papel",
        f"- Família: `{anim.get('rig', '?')}`; ataque `{anim.get('attack', '?')}`; nota: {anim.get('note', '-')}",
        (f"- Papel: **{u['role']}** -> colunas idle/walk de data/unit_anim.tsv = `idle_{u['role']}` / `walk_{u['role']}`. "
         "O modelo é feito NA POSE do papel (braços e arma como andam e param); os clipes seguram esses braços."
         if u["role"] else "- Papel: nenhum (idle e walk atuais da família)."), "",
        "## Mudanças pedidas (revisão final)",
        *[f"- [{effort}, impacto {impact}] {change}  \n  Veredito: {verdict}" for change, effort, impact, verdict in kept],
        *(["", "Não fazer (cortado na revisão):", *[f"- {change} ({verdict})" for change, _, _, verdict in cut]] if cut else []),
        *(["", "## Par confundível", *pair_rows] if pair_rows else []), "",
        "## A preencher pelo builder antes de modelar",
        "- Peça de identidade (uma, grande, no topo ou à frente): ",
        "- Paleta (matiz primário / secundário / terciário, topo claro, acento saturado no alto; nada de azul ou "
        "vermelho vivo em área grande, nada de preto chapado): ",
        "- Pose (o que cada mão faz, para onde a arma aponta, inclinação do tronco): ",
        "- Locomoção visível (pernas, rodas, asas): ", "",
    ]
    return "\n".join(lines)


TASK = """# TASK {unit}

Método: docs/MODEL-IMPROVE-METHOD.md. No máximo 5 iterações; cada uma termina com `hand_review.sh` e olhar o `review.png`.

- [ ] 0. Ler BRIEF.md, `tools/blender/units/{unit}.py`, a sheet atual (`artifacts/model-sheets/hand/{unit}/sheet.png` do
      checkout antigo) e preencher "A preencher" do brief.
- [ ] 1. SILHUETA primeiro: pose do papel, peça de identidade, arma na horizontal, anti-caixa (ombro > cintura > quadril,
      cunhas e chanfros, cabeça nunca caixa ou cilindro puro, pernas um pouco mais longas, ombro sem 90 graus).
      Julgar só a linha 1 do review.png (preto no branco: frente, lado, câmera de partida).
- [ ] 2. COR: slots da paleta (64x64, uma cor por peça, sem contorno preto), topo claro, acento saturado no alto,
      corpo fora do azul/vermelho de time. Julgar as linhas 2 e 3.
- [ ] 3. ESCALA DE PARTIDA: linhas 3 e 4 do review.png. O que não aparece ali sai ou engrossa.
- [ ] 4. Clipes: `clips.png` (idle, walk, ataque), `attack_gate.py`, `mesh_lint.py`.
- [ ] 5. REVISOR CEGO: aprova ou lista correções (prompt em docs/MODEL-IMPROVE-METHOD.md). Repetir de 1 a 4 até passar
      ou até a 5a iteração.
- [ ] 6. Relatar: iterações, veredito do revisor, norm/escala, tris, o que ficou de fora e por quê.

## Registro
| iteração | o que mudou | revisor |
|---|---|---|
"""


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--game", type=pathlib.Path)
    ap.add_argument("--race")
    ap.add_argument("--ids", nargs="*", default=[])
    ap.add_argument("--roles", action="store_true", help="print '<id> idle_<role> walk_<role>' for the registry")
    args = ap.parse_args(argv)
    game = args.game.resolve() if args.game else game_paths.game()
    text = (game / REPORT).read_text()
    table = units(text)
    chosen = [u for u, row in table.items() if u in args.ids or (args.race and row["race"].lower() == args.race.lower())]
    for unit in chosen:
        folder = ROOT / "briefs" / unit
        folder.mkdir(parents=True, exist_ok=True)
        for name, body in (("BRIEF.md", brief(unit, table[unit], anim_row(game, unit), pairs(text, unit))),
                           ("TASK.md", TASK.format(unit=unit))):
            if not (folder / name).exists():
                (folder / name).write_text(body)
        if args.roles and table[unit]["role"]:
            print(f"{unit}\tidle_{table[unit]['role']}\twalk_{table[unit]['role']}")
    print(f"briefs: {len(chosen)} unit(s) in {ROOT / 'briefs'}: {' '.join(chosen)}", file=sys.stderr)


if __name__ == "__main__":
    main()
