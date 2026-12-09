"""Public lab: dependency-aware content keys for incremental rendering."""
from dataclasses import asdict, dataclass
import hashlib
import json


@dataclass(frozen=True)
class Scene:
    content: str
    narration_digest: str
    style_version: str
    renderer_version: str


def cache_key(scene: Scene) -> str:
    encoded = json.dumps(asdict(scene), sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def render_plan(scenes: list[Scene], cached_keys: set[str]) -> list[str]:
    """Return an illustrative reuse/render decision per scene."""
    return ["reuse" if cache_key(scene) in cached_keys else "render" for scene in scenes]
