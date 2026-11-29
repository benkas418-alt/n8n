"""Download policy and persistent cache for football-data.co.uk (D123, D126).

football-data.co.uk asks private users for "at most light (twice per week maximum)
automated download" (contact.php, fair data usage policy, read 2026-11-29). The site updates
its results on Sunday and Wednesday nights and fixtures.csv on Tuesday and Friday afternoons.
A daily download therefore brings nothing new on most days.

Rules (D126):
- Each file is downloaded on the morning after the site updates it (Lubumbashi date):
  result files (one per season or country) on Monday and Thursday, fixtures.csv on
  Wednesday and Saturday. So each file is fetched at most twice a week, and the data are as
  fresh as with a daily download.
- A file that is not in the cache at all is fetched once, whatever the day (first run, or a
  cache lost after a restart: the log says "not in cache").
- At most one attempt per file and per day: a rerun of the daily cycle sends no request.
- A request carries If-Modified-Since / If-None-Match when the site gave them: an unchanged
  file comes back as "304 Not Modified", without its content.
- Every other day, and after any failure, the last valid file in the cache is used.
- A download replaces the cached file only after it passes the check given by the caller
  (readable CSV with the expected columns, no unexplained loss of rows).
- A replaced file is kept, gzipped, under `_versions/` for backtests.
- Every decision and every HTTP request is written to `_sync/sync_log.jsonl`.

`FOOTBALL_DATA_SYNC`: `auto` (default), `force` (download now, still at most once per file
and day) or `off` (never download).
"""

import gzip
import hashlib
import json
import logging
import os
from collections.abc import Callable
from datetime import UTC, datetime, timedelta
from pathlib import Path
from urllib.parse import urlsplit

from footintel.connectors.http import HttpClient, SourceUnavailable

log = logging.getLogger(__name__)

HOST = "www.football-data.co.uk"
# datetime.weekday() -> day name. Results: the mornings after the Sunday and Wednesday night
# updates. Fixtures: the mornings after the Tuesday and Friday afternoon updates.
RESULT_DAYS = {0: "Monday", 3: "Thursday"}
FIXTURE_DAYS = {2: "Wednesday", 5: "Saturday"}
FIXTURES = "fixtures.csv"
LOCAL_OFFSET = timedelta(hours=2)  # Africa/Lubumbashi, no daylight saving time
MODES = ("auto", "force", "off")


class NotCached(SourceUnavailable):
    """The file is not in the cache and today is not a download day."""


class FileRejected(ValueError):
    """A downloaded file failed its check; the cached version stays."""


def _now() -> datetime:
    return datetime.now(UTC)


class FootballDataCache:
    def __init__(self, root: Path, client: HttpClient, mode: str | None = None,
                 now: Callable[[], datetime] = _now):
        self.root = Path(root)
        self.client = client
        self.mode = (mode or os.environ.get("FOOTBALL_DATA_SYNC") or "auto").strip().lower()
        if self.mode not in MODES:
            raise ValueError(f"FOOTBALL_DATA_SYNC must be one of {MODES}, not {self.mode!r}")
        self.now = now
        self.sync_dir = self.root / "_sync"
        self.manifest_path = self.sync_dir / "manifest.json"
        self.log_path = self.sync_dir / "sync_log.jsonl"
        self.requests = 0  # real HTTP requests sent to football-data.co.uk by this instance
        client.add_request_hook(self._count)

    # -- bookkeeping -------------------------------------------------------------
    def _count(self, request) -> None:
        if urlsplit(str(request.url)).netloc.endswith("football-data.co.uk"):
            self.requests += 1

    def _manifest(self) -> dict:
        if self.manifest_path.exists():
            return json.loads(self.manifest_path.read_text(encoding="utf-8"))
        return {"files": {}}

    def _save_manifest(self, manifest: dict) -> None:
        self.sync_dir.mkdir(parents=True, exist_ok=True)
        tmp = self.manifest_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(manifest, indent=1, sort_keys=True), encoding="utf-8")
        os.replace(tmp, self.manifest_path)

    def _log(self, **entry) -> None:
        self.sync_dir.mkdir(parents=True, exist_ok=True)
        entry = {"at": self.now().isoformat(timespec="seconds"), "mode": self.mode, **entry}
        with self.log_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(entry, sort_keys=True) + "\n")

    def local_day(self) -> str:
        return (self.now() + LOCAL_OFFSET).date().isoformat()

    def _weekday(self) -> int:
        return (self.now() + LOCAL_OFFSET).weekday()

    @staticmethod
    def days_for(relpath: str) -> dict[int, str]:
        return FIXTURE_DAYS if relpath == FIXTURES else RESULT_DAYS

    def downloads_today(self) -> list[str]:
        """Kinds of file this Lubumbashi day may download: "results", "fixtures" or none."""
        day = self._weekday()
        return [k for k, days in (("results", RESULT_DAYS), ("fixtures", FIXTURE_DAYS)) if day in days]

    def info(self, relpath: str) -> dict:
        """Manifest entry of a cached file (sha256, rows, fetched_at...), or {}."""
        return self._manifest()["files"].get(relpath, {})

    # -- policy --------------------------------------------------------------------
    def _decision(self, relpath: str, refresh: bool, cached: bool) -> tuple[bool, str]:
        if self.mode == "off":
            return False, "sync off"
        if self.info(relpath).get("last_attempt_day") == self.local_day():
            return False, "already attempted today"
        if self.mode == "force":
            return True, "forced"
        if not cached:
            return True, "not in cache"
        days = self.days_for(relpath)
        if self._weekday() not in days:
            return False, "not a download day"
        if not refresh:
            return False, "finished season, cached"
        return True, f"{days[self._weekday()]} download"

    # -- main entry ------------------------------------------------------------------
    def get(self, url: str, relpath: str, *, refresh: bool,
            check: Callable[[bytes, bytes | None], int]) -> bytes:
        """Bytes of the file at `relpath`. `check(new, old)` returns the row count of a valid
        download or raises FileRejected; `refresh` is False for files that never change."""
        path = self.root / relpath
        cached = path.exists()
        go, reason = self._decision(relpath, refresh, cached)
        if go:
            self._download(url, relpath, path, check, reason)
        elif cached:
            self._log(relpath=relpath, action="cache", reason=reason, requests=0)
        if path.exists():
            return path.read_bytes()
        self._log(relpath=relpath, action="missing", reason=reason, requests=0)
        raise NotCached(f"{relpath} is not cached and was not downloaded ({reason})")

    def _download(self, url: str, relpath: str, path: Path,
                  check: Callable[[bytes, bytes | None], int], reason: str) -> None:
        manifest = self._manifest()
        entry = manifest["files"].setdefault(relpath, {})
        entry["last_attempt_day"] = self.local_day()
        self._save_manifest(manifest)  # recorded first: a crash never leads to a second try today
        before = self.requests
        old = path.read_bytes() if path.exists() else None
        record = {"relpath": relpath, "url": url, "reason": reason}
        # Conditional request: the site answers 304 without the file when it has not changed.
        cond = {}
        if old is not None and entry.get("last_modified"):
            cond["If-Modified-Since"] = entry["last_modified"]
        if old is not None and entry.get("etag"):
            cond["If-None-Match"] = entry["etag"]
        try:
            response = self.client.get(url, headers=cond or None)
            if response.status_code == 304 and old is not None:
                entry["checked_at"] = self.now().isoformat(timespec="seconds")
                self._save_manifest(manifest)
                self._log(**record, action="unchanged", http=304, requests=self.requests - before)
                return
            new = response.content
            rows = check(new, old)
        except (SourceUnavailable, FileRejected, ValueError) as exc:
            self._log(**record, action="failed", error=str(exc)[:300], requests=self.requests - before,
                      kept="previous file" if old is not None else "nothing")
            log.warning("football-data %s not replaced: %s", relpath, exc)
            return
        digest = hashlib.sha256(new).hexdigest()
        replaced = digest != entry.get("sha256")
        version = None
        if replaced and old is not None:
            stamp = entry.get("fetched_at", "unknown").replace(":", "")
            vdir = self.root / "_versions" / relpath
            vdir.mkdir(parents=True, exist_ok=True)
            version = vdir / f"{stamp}-{entry.get('sha256', 'unknown')[:8]}.csv.gz"
            with gzip.open(version, "wb") as fh:
                fh.write(old)
        if replaced:
            path.parent.mkdir(parents=True, exist_ok=True)
            tmp = path.with_suffix(path.suffix + ".tmp")
            tmp.write_bytes(new)
            os.replace(tmp, path)
            entry.update(sha256=digest, bytes=len(new), rows=rows,
                         fetched_at=self.now().isoformat(timespec="seconds"), url=url)
        entry["checked_at"] = self.now().isoformat(timespec="seconds")
        for header, key in (("Last-Modified", "last_modified"), ("ETag", "etag")):
            if response.headers.get(header):
                entry[key] = response.headers[header]
        self._save_manifest(manifest)
        self._log(**record, action="replaced" if replaced else "unchanged", sha256=digest[:16],
                  bytes=len(new), rows=rows, requests=self.requests - before,
                  version=str(version.relative_to(self.root)) if version else None)

    def summary(self, day: str | None = None) -> dict:
        """Counts of the log entries of one Lubumbashi day (default: today)."""
        day = day or self.local_day()
        out: dict = {"day": day, "requests": 0, "actions": {}}
        if not self.log_path.exists():
            return out
        for line in self.log_path.read_text(encoding="utf-8").splitlines():
            e = json.loads(line)
            at = datetime.fromisoformat(e["at"])
            if (at + LOCAL_OFFSET).date().isoformat() != day:
                continue
            out["requests"] += e.get("requests", 0)
            out["actions"][e["action"]] = out["actions"].get(e["action"], 0) + 1
        return out
