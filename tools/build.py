"""Build the Chrome Web Store upload zip for the extension.

Bundles only the runtime files (manifest, content script, icons) into
``build/easier-apply-v<version>.zip``. Dev-only files such as the README,
build tooling, and git history are excluded.
"""

from __future__ import annotations

import json
import zipfile
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BUILD_DIR = PROJECT_ROOT / "build"

INCLUDE = [
    "manifest.json",
    "content.js",
    "icons/icon16.png",
    "icons/icon48.png",
    "icons/icon128.png",
]


def main() -> None:
    manifest = json.loads((PROJECT_ROOT / "manifest.json").read_text(encoding="utf-8"))
    version = manifest["version"]

    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    out_path = BUILD_DIR / f"easier-apply-v{version}.zip"
    if out_path.exists():
        out_path.unlink()

    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for rel in INCLUDE:
            src = PROJECT_ROOT / rel
            if not src.exists():
                raise FileNotFoundError(f"Missing required file: {rel}")
            zf.write(src, arcname=rel)

    size_kb = out_path.stat().st_size / 1024
    print(f"Built {out_path.name} ({size_kb:.1f} KB)")
    print(f"  Path:    {out_path}")
    print(f"  Version: {version}")


if __name__ == "__main__":
    main()
