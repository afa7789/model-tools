"""Only the beast, for when its size changes and nobody else's does."""

from . import creatures


def build(stage):
    creatures.rebake(stage, "beast")
