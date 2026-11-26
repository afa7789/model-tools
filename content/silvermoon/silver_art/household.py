"""Only the wanderer, spouse and child."""

from . import creatures


def build(stage):
    creatures.rebake_household(stage)
