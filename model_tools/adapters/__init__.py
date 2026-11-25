"""Output contracts. An adapter turns the engine's results into what one game reads; the engine never names a game.
Registered by the name a profile's [output].adapter uses."""

REGISTRY = {}


def register(name):
    def keep(adapter):
        REGISTRY[name] = adapter
        return adapter

    return keep


def get(name):
    if name not in REGISTRY:
        raise KeyError(f"no output adapter {name!r}; known: {sorted(REGISTRY)}")
    return REGISTRY[name]
