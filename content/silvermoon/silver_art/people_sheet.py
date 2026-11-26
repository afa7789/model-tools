"""Only the neighbours, for when their clips change and the animals' do not."""

from . import creatures


def build(stage):
    creatures.rebake_people(stage)
