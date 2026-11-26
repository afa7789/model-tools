"""A project's profile: the only place a game's name, camera, palette and output contract may live."""

import tomllib
from dataclasses import dataclass, field
from pathlib import Path

PROJECTIONS = ("ortho", "perspective")


class ProfileError(ValueError):
    pass


@dataclass(frozen=True)
class Camera:
    projection: str
    yaw: float = 0.0
    pitch: float = 0.0
    ppu: float = 0.0
    fov: float = 0.0
    directions: int = 1


@dataclass(frozen=True)
class Output:
    adapter: str
    root: str
    options: dict = field(default_factory=dict)


@dataclass(frozen=True)
class Profile:
    name: str
    home: Path
    camera: Camera
    output: Output
    pixel: dict = field(default_factory=dict)
    palette: dict = field(default_factory=dict)
    gates: dict = field(default_factory=dict)
    sprite: dict = field(default_factory=dict)
    lowpoly: dict = field(default_factory=dict)

    def path(self, relative):
        """A path the profile names, resolved against the project that owns it."""
        return (self.home / relative).resolve()


def _camera(raw):
    projection = raw.get("projection")
    if projection not in PROJECTIONS:
        raise ProfileError(f"camera.projection must be one of {PROJECTIONS}, got {projection!r}")
    if projection == "ortho" and not raw.get("ppu"):
        raise ProfileError("an ortho camera needs camera.ppu (pixels per unit)")
    if projection == "perspective" and not raw.get("fov"):
        raise ProfileError("a perspective camera needs camera.fov")
    known = {k: raw[k] for k in ("yaw", "pitch", "ppu", "fov", "directions") if k in raw}
    return Camera(projection=projection, **known)


def _output(raw):
    if not raw.get("adapter") or not raw.get("root"):
        raise ProfileError("output needs adapter and root")
    options = {k: v for k, v in raw.items() if k not in ("adapter", "root")}
    return Output(adapter=raw["adapter"], root=raw["root"], options=options)


def parse(raw, home):
    for table in ("project", "camera", "output"):
        if table not in raw:
            raise ProfileError(f"profile lacks [{table}]")
    name = raw["project"].get("name")
    if not name:
        raise ProfileError("project.name is required")
    home = Path(home) / raw["project"].get("home", ".")
    return Profile(
        name=name,
        home=home,
        camera=_camera(raw["camera"]),
        output=_output(raw["output"]),
        pixel=raw.get("pixel", {}),
        palette=raw.get("palette", {}),
        gates=raw.get("gates", {}),
        sprite=raw.get("sprite", {}),
        lowpoly=raw.get("lowpoly", {}),
    )


def load(path):
    path = Path(path)
    with path.open("rb") as handle:
        return parse(tomllib.load(handle), path.parent)
