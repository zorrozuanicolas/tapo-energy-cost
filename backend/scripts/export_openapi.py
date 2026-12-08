"""Write the API's OpenAPI schema to a file, for the static API reference of the public demo.

Run it from `backend/` after changing an endpoint:

    uv run python -m scripts.export_openapi [output.json]

The default output is `frontend/public/api-docs/openapi.json`. A test fails when that file is out of date.
"""

import json
import sys
from pathlib import Path

from app.main import create_app
from app.settings import Settings

DEFAULT_OUTPUT = Path(__file__).resolve().parents[2] / "frontend" / "public" / "api-docs" / "openapi.json"


def main(argv: list[str]) -> int:
    output = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    # The schema does not depend on the settings; the poller is off so none of them has to be valid for it.
    schema = create_app(Settings(_env_file=None, poller_enabled=False)).openapi()
    output.parent.mkdir(parents=True, exist_ok=True)
    # LF line endings and a final newline on every platform, so the file does not change between machines.
    output.write_text(json.dumps(schema, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"Wrote {output}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
