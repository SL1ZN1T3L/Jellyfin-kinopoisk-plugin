#!/usr/bin/env python3
"""Add or update a plugin version entry in Jellyfin manifest.json."""
import sys
import json
import datetime
import pathlib

version = sys.argv[1]
checksum = sys.argv[2]
repo = sys.argv[3]

manifest_path = pathlib.Path("manifest.json")
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

plugin = manifest[0]
plugin["versions"] = [v for v in plugin["versions"] if v["version"] != version]

entry = {
    "version": version,
    "changelog": "См. примечания к релизу на GitHub.",
    "targetAbi": "10.9.0.0",
    "sourceUrl": f"https://github.com/{repo}/releases/download/v{version}/Jellyfin.Plugin.Kinopoisk_{version}.zip",
    "checksum": "sha256:" + checksum,
    "timestamp": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
}

plugin["versions"].insert(0, entry)
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"manifest.json updated: version {version}, checksum {checksum}")
