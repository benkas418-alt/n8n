"""D123, D126: football-data.co.uk is downloaded on the mornings after the site updates its
files (results Monday and Thursday, fixtures Wednesday and Saturday), through a checked,
versioned cache. Every test counts the HTTP requests that really reach the transport.
SYNTHETIC DATA ONLY: team names start with "Synthetic FC"."""

import gzip
import json
from datetime import UTC, datetime, timedelta

import httpx
import pytest

from footintel.config import Settings
from footintel.connectors.football_data_cache import NotCached
from footintel.connectors.football_data_uk import FootballDataUK
from footintel.connectors.http import HttpClient

HEADER = "Div,Date,Time,HomeTeam,AwayTeam,FTHG,FTAG,FTR,AvgH,AvgD,AvgA\n"


def season_csv(n: int) -> bytes:
    rows = "".join(f"E0,{1 + i % 28:02d}/08/2026,15:00,Synthetic FC {i},Synthetic FC {i + 50},1,0,H,2.0,3.4,4.0\n"
                   for i in range(n))
    return (HEADER + rows).encode()


FIXTURES = (HEADER.replace(",FTHG,FTAG,FTR", "") +
            "E0,05/12/2026,15:00,Synthetic FC A,Synthetic FC B,2.1,3.3,3.6\n").encode()

# Lubumbashi dates, 03:23 UTC (05:23 in Lubumbashi), from Monday 2026-11-30.
def day(d: int, hour: int = 3) -> datetime:
    return datetime(2026, 11, 30, hour, 23, tzinfo=UTC) + timedelta(days=d)


MONDAY, TUESDAY, WEDNESDAY, THURSDAY, FRIDAY, SATURDAY, SUNDAY = (day(i) for i in range(7))
SEASON = "/mmz4281/2627/E0.csv"


class Server:
    """Stands in for football-data.co.uk and counts every request it receives. Each file has a
    Last-Modified stamp; a request with the same If-Modified-Since gets 304 without content."""

    def __init__(self):
        self.files: dict[str, bytes] = {SEASON: season_csv(20), "/fixtures.csv": FIXTURES}
        self.stamps: dict[str, str] = {}
        self.status = 200
        self.requests: list[str] = []

    def put(self, path: str, content: bytes) -> None:
        self.files[path] = content
        self.stamps[path] = f"stamp-{len(self.stamps)}-{len(content)}"

    def __call__(self, request: httpx.Request) -> httpx.Response:
        path = request.url.path
        self.requests.append(path)
        if self.status != 200:
            return httpx.Response(self.status)
        stamp = self.stamps.get(path)
        if stamp and request.headers.get("If-Modified-Since") == stamp:
            return httpx.Response(304)
        return httpx.Response(200, content=self.files.get(path, b"<html>not found</html>"),
                              headers={"Last-Modified": stamp} if stamp else {})


@pytest.fixture
def server():
    return Server()


def connector(tmp_path, server, when, mode="auto"):
    settings = Settings(_env_file=None, data_dir=tmp_path / "data", http_min_interval_seconds=0,
                        http_max_retries=1)
    client = HttpClient(settings, transport=httpx.MockTransport(server))
    return FootballDataUK(settings, client=client, mode=mode, now=lambda: when)


def log_entries(tmp_path):
    path = tmp_path / "data/raw/football_data_uk/_sync/sync_log.jsonl"
    return [json.loads(x) for x in path.read_text().splitlines()]


def test_each_kind_of_file_follows_the_mornings_after_the_site_updates(tmp_path, server):
    """Results Monday and Thursday, fixtures Wednesday and Saturday; nothing on the other days."""
    def run(when):
        c = connector(tmp_path, server, when)
        c.fetch_season(2026, "E0", current_season=True)
        c.fetch_fixtures()
        return [p for p in server.requests[run.seen:]], c

    run.seen = 0
    plan = {MONDAY: [SEASON, "/fixtures.csv"],  # fixtures not in cache yet: fetched once
            TUESDAY: [], WEDNESDAY: ["/fixtures.csv"], THURSDAY: [SEASON], FRIDAY: [],
            SATURDAY: ["/fixtures.csv"], SUNDAY: []}
    for when, expected in plan.items():
        got, c = run(when)
        run.seen = len(server.requests)
        assert got == expected, when
        assert c.cache.requests == len(expected)
    assert server.requests.count(SEASON) == 2 and server.requests.count("/fixtures.csv") == 3
    reasons = {e["reason"] for e in log_entries(tmp_path) if e["action"] in ("replaced", "unchanged")}
    assert reasons == {"not in cache", "Wednesday download", "Thursday download", "Saturday download"}


def test_one_request_per_file_on_a_download_day_and_none_on_a_rerun(tmp_path, server):
    c = connector(tmp_path, server, MONDAY)
    assert len(c.fetch_season(2026, "E0", current_season=True)) == 20
    c.fetch_fixtures()
    assert server.requests == [SEASON, "/fixtures.csv"] and c.cache.requests == 2
    # Rerun of the daily cycle the same Monday: a new process, no request, same data.
    rerun = connector(tmp_path, server, MONDAY.replace(hour=17))
    assert len(rerun.fetch_season(2026, "E0", current_season=True)) == 20
    rerun.fetch_fixtures()
    assert len(server.requests) == 2 and rerun.cache.requests == 0
    assert rerun.cache.summary("2026-11-30")["requests"] == 2


def test_a_missing_file_is_fetched_on_any_day_and_the_log_says_why(tmp_path, server):
    c = connector(tmp_path, server, TUESDAY)
    assert len(c.fetch_season(2026, "E0", current_season=True)) == 20
    assert server.requests == [SEASON]
    assert [e["reason"] for e in log_entries(tmp_path)] == ["not in cache"]


def test_an_unchanged_file_comes_back_as_304_without_content(tmp_path, server):
    server.put(SEASON, season_csv(20))
    connector(tmp_path, server, MONDAY).fetch_season(2026, "E0", current_season=True)
    thu = connector(tmp_path, server, THURSDAY)
    assert len(thu.fetch_season(2026, "E0", current_season=True)) == 20
    assert thu.cache.requests == 1
    last = log_entries(tmp_path)[-1]
    assert (last["action"], last["http"], last["requests"]) == ("unchanged", 304, 1)
    # A new file on the site: the next Monday downloads it in full.
    server.put(SEASON, season_csv(24))
    assert len(connector(tmp_path, server, day(7)).fetch_season(2026, "E0", current_season=True)) == 24


def test_cache_survives_a_restart_and_serves_other_days(tmp_path, server):
    connector(tmp_path, server, MONDAY).fetch_season(2026, "E0", current_season=True)
    server.files[SEASON] = season_csv(25)
    # A new process two days later (as after a container restart): read from the cache.
    later = connector(tmp_path, server, WEDNESDAY)
    assert len(later.fetch_season(2026, "E0", current_season=True)) == 20
    assert len(server.requests) == 1
    # Thursday: the file is refreshed once.
    thu = connector(tmp_path, server, THURSDAY)
    assert len(thu.fetch_season(2026, "E0", current_season=True)) == 25
    assert len(server.requests) == 2


def test_a_finished_season_is_downloaded_once_then_never_again(tmp_path, server):
    server.files["/mmz4281/2526/E0.csv"] = season_csv(30)
    connector(tmp_path, server, MONDAY).fetch_season(2025, "E0", current_season=False)
    connector(tmp_path, server, THURSDAY).fetch_season(2025, "E0", current_season=False)
    assert server.requests == ["/mmz4281/2526/E0.csv"]


def test_invalid_or_shrunk_download_keeps_the_last_valid_file(tmp_path, server):
    connector(tmp_path, server, MONDAY).fetch_season(2026, "E0", current_season=True)
    server.files[SEASON] = b"<!DOCTYPE html><html>maintenance</html>"
    c = connector(tmp_path, server, THURSDAY)
    assert len(c.fetch_season(2026, "E0", current_season=True)) == 20
    server.files[SEASON] = season_csv(5)  # 5 rows against 20: refused
    nxt = connector(tmp_path, server, day(7))
    assert len(nxt.fetch_season(2026, "E0", current_season=True)) == 20
    failed = [e for e in log_entries(tmp_path) if e["action"] == "failed"]
    assert len(failed) == 2 and all(e["kept"] == "previous file" for e in failed)
    assert "not a CSV" in failed[0]["error"] and "5 rows against 20" in failed[1]["error"]


def test_server_error_keeps_the_last_valid_file_and_is_not_retried_the_same_day(tmp_path, server):
    connector(tmp_path, server, MONDAY).fetch_season(2026, "E0", current_season=True)
    server.status = 503
    c = connector(tmp_path, server, THURSDAY)
    assert len(c.fetch_season(2026, "E0", current_season=True)) == 20
    assert c.cache.requests == 1  # http_max_retries=1: one real request
    again = connector(tmp_path, server, THURSDAY.replace(hour=18))
    again.fetch_season(2026, "E0", current_season=True)
    assert again.cache.requests == 0 and len(server.requests) == 2


def test_replaced_file_is_kept_as_a_version(tmp_path, server):
    connector(tmp_path, server, MONDAY).fetch_season(2026, "E0", current_season=True)
    server.files[SEASON] = season_csv(24)
    connector(tmp_path, server, THURSDAY).fetch_season(2026, "E0", current_season=True)
    versions = list((tmp_path / "data/raw/football_data_uk/_versions/2627/E0.csv").glob("*.csv.gz"))
    assert len(versions) == 1
    assert gzip.decompress(versions[0].read_bytes()) == season_csv(20)
    replaced = [e for e in log_entries(tmp_path) if e["action"] == "replaced"]
    assert replaced[-1]["version"].startswith("_versions/2627/E0.csv/")


def test_fixtures_snapshot_keeps_its_download_time_on_later_reads(tmp_path, server):
    first = connector(tmp_path, server, WEDNESDAY).fetch_fixtures()
    later = connector(tmp_path, server, THURSDAY).fetch_fixtures()
    labels = {o.snapshot_label for r in first + later for o in r.odds if o.snapshot_label.startswith("fixtures@")}
    assert labels == {"fixtures@2026-12-02T03:23Z"}


def test_force_and_off_modes(tmp_path, server):
    forced = connector(tmp_path, server, TUESDAY, mode="force")
    forced.fetch_season(2026, "E0", current_season=True)
    forced.fetch_season(2026, "E0", current_season=True)  # once per file and day, even forced
    assert server.requests == [SEASON]
    off = connector(tmp_path, server, THURSDAY, mode="off")
    off.fetch_season(2026, "E0", current_season=True)
    assert len(server.requests) == 1
    with pytest.raises(NotCached):
        connector(tmp_path / "empty", server, MONDAY, mode="off").fetch_fixtures()
    with pytest.raises(ValueError):
        connector(tmp_path, server, MONDAY, mode="sometimes")


def test_files_come_from_the_host_that_serves_them():
    """5/12/2026: www.football-data.co.uk redirects every file, so each file cost two requests."""
    from urllib.parse import urlsplit

    from footintel.connectors.football_data_uk import BASE_URL

    assert urlsplit(BASE_URL).netloc == "football-data.co.uk"
