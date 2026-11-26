"""Only the troops, for when their looks change and the rest does not."""

from . import creatures


def build(stage):
    creatures.rebake_troops(stage)
