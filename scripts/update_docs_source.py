#!/usr/bin/env python3
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/update_docs_source.py sources/<source>.json")
        return 1

    manifest_path = Path(sys.argv[1]).resolve()
    repo_root = manifest_path.parent.parent

    with manifest_path.open("r", encoding="utf-8") as f:
        manifest = json.load(f)

    source_type = manifest["type"]
    base_url = manifest["base_url"]
    output_dir = (repo_root / manifest["output_dir"]).resolve()

    if source_type == "docsify":
        script = repo_root / "scripts" / "mirror_docsify_docs.py"
        cmd = [sys.executable, str(script), base_url, str(output_dir)]
        raise SystemExit(subprocess.call(cmd))

    print(f"Unsupported source type: {source_type}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
