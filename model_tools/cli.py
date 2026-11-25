"""mt: the model-tools command. `mt <tool> ... --profile <profile.toml>`.

Tools share one engine (model_tools.core):
  lowpoly  procedural low-poly models, rig and clips -> GLB
  sprite   3D -> pixel sprites, atlas and manifest
  check    the gates a profile declares
  profile  show a profile as the engine reads it
"""

import argparse
import sys
from dataclasses import asdict

from .core import profile as profiles

TOOLS = ("lowpoly", "sprite", "check")


def _parser():
    parser = argparse.ArgumentParser(prog="mt", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    tools = parser.add_subparsers(dest="tool", required=True)
    for name in (*TOOLS, "profile"):
        tool = tools.add_parser(name)
        tool.add_argument("--profile", required=True, help="the project's profile.toml")
        tool.add_argument("rest", nargs="*", help="stage and its arguments")
    return parser


def main(argv=None):
    args = _parser().parse_args(argv)
    try:
        profile = profiles.load(args.profile)
    except (OSError, profiles.ProfileError) as error:
        print(f"mt: {error}", file=sys.stderr)
        return 2
    if args.tool == "profile":
        shown = asdict(profile)
        shown["home"] = str(profile.home)
        for key, value in shown.items():
            print(f"{key}: {value}")
        return 0
    print(f"mt {args.tool}: not migrated yet; {profile.name} still runs its own entry point", file=sys.stderr)
    return 3


if __name__ == "__main__":
    sys.exit(main())
