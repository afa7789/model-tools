"""mt: the model-tools command. `mt <tool> --profile <profile.toml> <stage> [args]`.

Tools share one engine (model_tools.core):
  sprite   bake [group ...] [--out DIR]   3D -> pixel sprites, atlas and manifest
           check                          the sprite gates (projection, footing) and review scenes
  lowpoly  review <id> <family>           build a unit's GLB and its review sheet
           install [id ...]               copy the GLBs into the game
  profile  show                           the profile as the engine reads it
"""

import argparse
import os
import subprocess
import sys
from dataclasses import asdict
from pathlib import Path

from .core import blender
from .core import profile as profiles

REPO = Path(__file__).resolve().parents[1]
NOT_SET = 3


def _parser():
    parser = argparse.ArgumentParser(prog="mt", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("tool", choices=("sprite", "lowpoly", "profile"))
    parser.add_argument("--profile", required=True, help="the project's profile.toml")
    parser.add_argument("--out", help="sprite: write here instead of the game's sprite folder")
    parser.add_argument("stage", nargs="?", default="show")
    parser.add_argument("rest", nargs="*")
    return parser


def _missing(profile, tool, key):
    print(f"mt {tool}: profile {profile.name} has no [{tool}].{key}", file=sys.stderr)
    return NOT_SET


def _sprite(profile, stage, rest, out):
    entry = profile.sprite.get("entry")
    if not entry:
        return _missing(profile, "sprite", "entry")
    if stage not in ("bake", "check"):
        print("mt sprite: stages are bake and check", file=sys.stderr)
        return 2
    env = dict(os.environ, MT_HOME=str(profile.home.resolve()))
    env["MT_OUT"] = str(Path(out).resolve()) if out else str(profile.path(profile.output.root))
    env["MT_RUNS"] = str(profile.path(profile.sprite.get("runs", "artifacts/runs/art")))
    groups = rest if stage == "bake" else ["check", "compose"]
    return subprocess.run(blender.command(REPO / entry, groups), env=env, check=False).returncode


def _lowpoly(profile, stage, rest):
    script = profile.lowpoly.get(stage)
    if not script:
        return _missing(profile, "lowpoly", stage)
    env = dict(os.environ, CF_GAME=str(profile.home.resolve()))
    path = REPO / script
    if path.suffix == ".py":
        extra = ["--game", env["CF_GAME"], "--write"] if stage == "install" else []
        return subprocess.run([sys.executable, str(path), *extra, *rest], env=env, cwd=REPO, check=False).returncode
    return subprocess.run([str(path), *rest], env=env, cwd=REPO, check=False).returncode


def _show(profile):
    shown = asdict(profile)
    shown["home"] = str(profile.home)
    for key, value in shown.items():
        print(f"{key}: {value}")
    return 0


def main(argv=None):
    args = _parser().parse_args(argv)
    try:
        profile = profiles.load(args.profile)
    except (OSError, profiles.ProfileError) as error:
        print(f"mt: {error}", file=sys.stderr)
        return 2
    if args.tool == "profile":
        return _show(profile)
    if args.tool == "sprite":
        return _sprite(profile, args.stage, args.rest, args.out)
    return _lowpoly(profile, args.stage, args.rest)


if __name__ == "__main__":
    sys.exit(main())
