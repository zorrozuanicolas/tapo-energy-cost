"""The API reference published with the demo must match what the code generates."""

import json
from pathlib import Path

from app.main import create_app
from app.settings import Settings

# Written by `scripts/export_openapi.py`, served by the demo as a static page.
REFERENCE = Path(__file__).resolve().parents[2] / "frontend" / "public" / "api-docs" / "openapi.json"


def test_the_published_openapi_schema_is_up_to_date() -> None:
    assert REFERENCE.is_file(), "Missing API reference: run `uv run python -m scripts.export_openapi`"
    generated = create_app(Settings(_env_file=None, poller_enabled=False)).openapi()

    published = json.loads(REFERENCE.read_text(encoding="utf-8"))

    # A round trip through JSON, so that both sides are plain data (no tuples or other types).
    assert published == json.loads(json.dumps(generated)), (
        "The API changed but the published reference did not: run `uv run python -m scripts.export_openapi`"
    )
