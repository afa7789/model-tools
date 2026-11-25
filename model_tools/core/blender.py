"""Runs a script inside headless Blender. The only place that knows how Blender is started."""

import os
import subprocess

BASE = ("-b", "--factory-startup", "-noaudio", "--python-exit-code", "1")


def command(script, args=(), blender=None):
    blender = blender or os.environ.get("BLENDER", "blender")
    return [blender, *BASE, "--python", str(script), "--", *map(str, args)]


def run(script, args=(), blender=None, cwd=None, log=None):
    """Exit status of the run; output goes to `log` when given."""
    if log is None:
        return subprocess.run(command(script, args, blender), cwd=cwd, check=False).returncode
    with open(log, "w") as out:
        return subprocess.run(command(script, args, blender), cwd=cwd, stdout=out, stderr=subprocess.STDOUT, check=False).returncode
