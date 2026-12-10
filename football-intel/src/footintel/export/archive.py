"""Durable history (D130, phase 0): a daily copy of the decision and ticket history, outside the
runner.

The cycle's whole state (database dump, models, raw files: about 120 MB) lives in a GitHub
artifact kept 90 days. The history the owner must never lose is small: the tickets archive, the
scenario journal (D129), the ticket inputs of each day and the scenario weights. Each run uploads
them, compressed, to the private Supabase Storage bucket `fi-archive`, reads each file back and
checks its SHA-256 before it reports success. A day's folder is never overwritten.

Layout: daily/<YYYY-MM-DD>/<name>.gz and daily/<YYYY-MM-DD>/manifest.json.
"""

import gzip
import hashlib
import json
import logging
from datetime import date
from pathlib import Path

import httpx

log = logging.getLogger(__name__)

BUCKET = "fi-archive"
# Files of the artifacts folder that make up the history (directories: every file in them).
FILES = ("tickets_archive.json", "counter_archive.json", "scenario_weights.json", "betpawa_pasted.csv")  # last: D135
DIRS = ("ticket_inputs", "decisions")  # decisions: D131, phase 1


def collect(artifacts_dir) -> dict[str, bytes]:
    """name -> raw bytes of each history file present."""
    root = Path(artifacts_dir)
    out: dict[str, bytes] = {}
    for name in FILES:
        p = root / name
        if p.exists():
            out[name] = p.read_bytes()
    for d in DIRS:
        for p in sorted((root / d).glob("*.json")) if (root / d).exists() else []:
            out[f"{d}/{p.name}"] = p.read_bytes()
    return out


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


class Storage:
    """The few Supabase Storage calls the archive needs (REST, secret key)."""

    def __init__(self, url: str, secret_key: str, http: httpx.Client | None = None):
        self.base = f"{url.rstrip('/')}/storage/v1/object"
        self.headers = {"apikey": secret_key, "Authorization": f"Bearer {secret_key}"}
        self.http = http or httpx.Client(timeout=120)

    def put(self, path: str, body: bytes, content_type: str) -> None:
        r = self.http.post(f"{self.base}/{BUCKET}/{path}", content=body,
                           headers={**self.headers, "Content-Type": content_type, "x-upsert": "false"})
        r.raise_for_status()

    def get(self, path: str) -> bytes | None:
        r = self.http.get(f"{self.base}/{BUCKET}/{path}", headers=self.headers)
        if r.status_code in (400, 404):
            return None
        r.raise_for_status()
        return r.content


def upload_day(storage: Storage, files: dict[str, bytes], day: date) -> dict:
    """Upload each file compressed, read it back and compare the hash. A day already archived is
    left as it is (first version wins)."""
    prefix = f"daily/{day.isoformat()}"
    if storage.get(f"{prefix}/manifest.json") is not None:
        return {"day": day.isoformat(), "status": "already archived"}
    manifest = {"day": day.isoformat(), "files": {}}
    for name, raw in files.items():
        gz = gzip.compress(raw, mtime=0)
        key = f"{prefix}/{name}.gz"
        storage.put(key, gz, "application/gzip")
        back = storage.get(key)
        if back is None or _sha(gzip.decompress(back)) != _sha(raw):
            raise RuntimeError(f"archive check failed for {key}")
        manifest["files"][name] = {"sha256": _sha(raw), "bytes": len(raw), "gz_bytes": len(gz)}
    # The manifest goes last: its presence means every file was written and checked.
    storage.put(f"{prefix}/manifest.json", json.dumps(manifest, indent=1).encode(), "application/json")
    manifest["status"] = "archived"
    return manifest


def restore_day(storage: Storage, day: date, dest) -> dict:
    """Write back the files of one archived day under `dest`, checking each hash."""
    prefix = f"daily/{day.isoformat()}"
    raw = storage.get(f"{prefix}/manifest.json")
    if raw is None:
        raise FileNotFoundError(f"no archive for {day}")
    manifest = json.loads(raw)
    for name, meta in manifest["files"].items():
        body = gzip.decompress(storage.get(f"{prefix}/{name}.gz") or b"")
        if _sha(body) != meta["sha256"]:
            raise RuntimeError(f"restored {name} does not match its hash")
        out = Path(dest) / name
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(body)
    return manifest
