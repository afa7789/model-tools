"""Only what a seat keeps, for when its models change and nobody else's do."""

import os

from . import creatures, ranch, records


def build(stage):
    meta = records.load("creatures")
    fresh = {name: creatures._animal(stage, name) for name in ranch.ANIMALS if name in os.environ.get("RANCH_ONLY", name).split(",")}
    meta["sprites"] = [s for s in meta["sprites"] if s["id"] not in fresh] + list(fresh.values())
    records.save("creatures", meta)
