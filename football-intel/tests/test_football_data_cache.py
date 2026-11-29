"""D123: football-data.co.uk is downloaded on Wednesday and Saturday only, through a checked,
versioned cache. Every test counts the HTTP requests that really reach the transport.
SYNTHETIC DATA ONLY: team names start with "Synthetic FC"."""

import gzip
import json
from datetime import UTC, datetime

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

# Lubumbashi dates: 2026-12-02 is a Wednesday, 2026-11-30 a Monday, 2026-12-05 a Saturday.
WEDNESDAY = datetime(2026, 12, 2, 3, 23, tzinfo=UTC)
MONDAY = datetime(2026, 11, 30, 3, 23, tzinfo=UTC)
SATURDAY = datetime(2026, 12, 5, 3, 23, tzinfo=UTC)


class Server:
    """Stands in for football-data.co.uk and counts every request it receives."""

    def __init__(self):
        self.files: dict[str, bytes] = {"/mmz4281/2627/E0.csv": season_csv(20), "/fixtures.csv": FIXTURES}
        self.status = 200
        self.requests: list[str] = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        self.requests.append(request.url.path)
        if self.status != 200:
            return httpx.Response(self.status)
        return httpx.Response(200, content=self.files.get(request.url.path, b"<html>not found</html>"))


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


def test_no_request_outside_wednesday_and_saturday(tmp_path, server):
    c = connector(tmp_path, server, MONDAY)
    with pytest.raises(NotCached):
        c.fetch_season(2026, "E0", current_season=True)
    with pytest.raises(NotCached):
        c.fetch_fixtures()
    assert server.requests == [] and c.cache.requests == 0
    assert {e["action"] for e in log_entries(tmp_path)} == {"missing"}


def test_one_request_per_file_on_a_download_day_and_none_on_a_rerun(tmp_path, server):
    c = connector(tmp_path, server, WEDNESDAY)
    assert len(c.fetch_season(2026, "E0", current_season=True)) == 20
    c.fetch_fixtures()
    assert server.requests == ["/mmz4281/2627/E0.csv", "/fixtures.csv"] and c.cache.requests == 2
    # Rerun of the daily cycle the same Wednesday: a new process, no request, same data.
    rerun = connector(tmp_path, server, WEDNESDAY.replace(hour=17))
    assert len(rerun.fetch_season(2026, "E0", current_season=True)) == 20
    rerun.fetch_fixtures()
    assert len(server.requests) == 2 and rerun.cache.requests == 0
    assert rerun.cache.summary("2026-12-02")["requests"] == 2


def test_cache_survives_a_restart_and_serves_other_days(tmp_path, server):
    connector(tmp_path, server, WEDNESDAY).fetch_season(2026, "E0", current_season=True)
    server.files["/mmz4281/2627/E0.csv"] = season_csv(25)
    # A new process two days later (as after a container restart): read from the cache.
    later = connector(tmp_path, server, datetime(2026, 12, 4, 3, 23, tzinfo=UTC))
    assert len(later.fetch_season(2026, "E0", current_season=True)) == 20
    assert len(server.requests) == 1
    # Saturday: the file is refreshed once.
    sat = connector(tmp_path, server, SATURDAY)
    assert len(sat.fetch_season(2026, "E0", current_season=True)) == 25
    assert len(server.requests) == 2


def test_a_finished_season_is_downloaded_once_then_never_again(tmp_path, server):
    server.files["/mmz4281/2526/E0.csv"] = season_csv(30)
    connector(tmp_path, server, WEDNESDAY).fetch_season(2025, "E0", current_season=False)
    connector(tmp_path, server, SATURDAY).fetch_season(2025, "E0", current_season=False)
    assert server.requests == ["/mmz4281/2526/E0.csv"]


def test_invalid_or_shrunk_download_keeps_the_last_valid_file(tmp_path, server):
    connector(tmp_path, server, WEDNESDAY).fetch_season(2026, "E0", current_season=True)
    server.files["/mmz4281/2627/E0.csv"] = b"<!DOCTYPE html><html>maintenance</html>"
    c = connector(tmp_path, server, SATURDAY)
    assert len(c.fetch_season(2026, "E0", current_season=True)) == 20
    server.files["/mmz4281/2627/E0.csv"] = season_csv(5)  # 5 rows against 20: refused
    nxt = connector(tmp_path, server, datetime(2026, 12, 9, 3, 23, tzinfo=UTC))
    assert len(nxt.fetch_season(2026, "E0", current_season=True)) == 20
    failed = [e for e in log_entries(tmp_path) if e["action"] == "failed"]
    assert len(failed) == 2 and all(e["kept"] == "previous file" for e in failed)
    assert "not a CSV" in failed[0]["error"] and "5 rows against 20" in failed[1]["error"]


def test_server_error_keeps_the_last_valid_file_and_is_not_retried_the_same_day(tmp_path, server):
    connector(tmp_path, server, WEDNESDAY).fetch_season(2026, "E0", current_season=True)
    server.status = 503
    c = connector(tmp_path, server, SATURDAY)
    assert len(c.fetch_season(2026, "E0", current_season=True)) == 20
    assert c.cache.requests == 1  # http_max_retries=1: one real request
    again = connector(tmp_path, server, SATURDAY.replace(hour=18))
    again.fetch_season(2026, "E0", current_season=True)
    assert again.cache.requests == 0 and len(server.requests) == 2


def test_replaced_file_is_kept_as_a_version(tmp_path, server):
    connector(tmp_path, server, WEDNESDAY).fetch_season(2026, "E0", current_season=True)
    server.files["/mmz4281/2627/E0.csv"] = season_csv(24)
    connector(tmp_path, server, SATURDAY).fetch_season(2026, "E0", current_season=True)
    versions = list((tmp_path / "data/raw/football_data_uk/_versions/2627/E0.csv").glob("*.csv.gz"))
    assert len(versions) == 1
    assert gzip.decompress(versions[0].read_bytes()) == season_csv(20)
    replaced = [e for e in log_entries(tmp_path) if e["action"] == "replaced"]
    assert replaced[-1]["version"].startswith("_versions/2627/E0.csv/")


def test_fixtures_snapshot_keeps_its_download_time_on_later_reads(tmp_path, server):
    first = connector(tmp_path, server, WEDNESDAY).fetch_fixtures()
    later = connector(tmp_path, server, datetime(2026, 12, 3, 3, 23, tzinfo=UTC)).fetch_fixtures()
    labels = {o.snapshot_label for r in first + later for o in r.odds if o.snapshot_label.startswith("fixtures@")}
    assert labels == {"fixtures@2026-12-02T03:23Z"}


def test_force_and_off_modes(tmp_path, server):
    forced = connector(tmp_path, server, MONDAY, mode="force")
    forced.fetch_season(2026, "E0", current_season=True)
    forced.fetch_season(2026, "E0", current_season=True)  # once per file and day, even forced
    assert server.requests == ["/mmz4281/2627/E0.csv"]
    off = connector(tmp_path, server, SATURDAY, mode="off")
    off.fetch_season(2026, "E0", current_season=True)
    assert len(server.requests) == 1
    with pytest.raises(ValueError):
        connector(tmp_path, server, MONDAY, mode="sometimes")
