import hashlib
from pathlib import Path

from fastapi.templating import Jinja2Templates

from dpp import gliederungen

TEMPLATES_DIR = Path(__file__).parent / "templates"
CSS_PATH = Path(__file__).parent / "static" / "css" / "output.css"
STATIC_CSS_VERSION = hashlib.sha256(CSS_PATH.read_bytes()).hexdigest()[:12]

templates = Jinja2Templates(directory=str(TEMPLATES_DIR))
templates.env.globals["static_css_version"] = STATIC_CSS_VERSION


class _GliederungHelper:
    """Jinja global exposing the Gliederung config registry to templates:
    gliederungen.name(slug), gliederungen.exists(slug), gliederungen.ordered().
    Delegates to the (lru_cached) registry so tests and deployments pick up
    their configured file; see dpp.gliederungen."""

    def ordered(self):
        return gliederungen.get_registry().ordered()

    def name(self, slug: str) -> str:
        return gliederungen.get_registry().name(slug)

    def exists(self, slug: str) -> bool:
        return gliederungen.get_registry().exists(slug)


templates.env.globals["gliederungen"] = _GliederungHelper()
