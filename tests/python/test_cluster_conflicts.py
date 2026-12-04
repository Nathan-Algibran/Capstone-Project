"""White box tests for scripts/cluster_conflicts.py.

The database is faked. DBSCAN itself runs for real so the label mapping,
noise counting, and update statements are exercised with actual data.
"""

from __future__ import annotations

import sys
from unittest.mock import MagicMock


class FakeCursor:
    def __init__(self, connection):
        self.connection = connection

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, traceback):
        return False

    def execute(self, sql, params=None):
        self.connection.executed.append((sql, params))

    def fetchall(self):
        return list(self.connection.rows)


class FakeConnection:
    def __init__(self, rows):
        self.rows = rows
        self.executed = []
        self.commits = 0
        self.closed = False

    def cursor(self):
        return FakeCursor(self)

    def commit(self):
        self.commits += 1

    def close(self):
        self.closed = True


def _updates(connection):
    return [
        (sql, params)
        for sql, params in connection.executed
        if sql.strip().upper().startswith("UPDATE")
    ]


def _run(cluster_conflicts, monkeypatch, connection, argv=None):
    argv = argv or [
        "cluster_conflicts.py",
        "--eps-km",
        "2.0",
        "--min-samples",
        "3",
    ]
    monkeypatch.setattr(sys, "argv", argv)
    monkeypatch.setattr(
        cluster_conflicts.pymysql, "connect", MagicMock(return_value=connection)
    )
    cluster_conflicts.main()


def test_main_stops_when_no_conflict_rows(
    cluster_conflicts, monkeypatch, capsys
):
    connection = FakeConnection([])

    _run(cluster_conflicts, monkeypatch, connection)

    output = capsys.readouterr().out
    assert "Tidak ada data konflik dengan koordinat." in output
    assert _updates(connection) == []
    assert connection.commits == 0
    assert connection.closed is True


def test_main_clusters_points_and_marks_noise(
    cluster_conflicts, monkeypatch, capsys
):
    connection = FakeConnection(
        [
            (1, -1.0, 101.0),
            (2, -1.00001, 101.00001),
            (3, -1.00002, 101.00002),
            (4, -2.0, 102.0),
        ]
    )

    _run(cluster_conflicts, monkeypatch, connection)

    output = capsys.readouterr().out
    assert "Total titik konflik: 4" in output
    assert "Cluster ditemukan: 1" in output
    assert "Titik noise (tidak terkluster): 1" in output
    assert "Cluster 0: 3 titik" in output
    assert "Noise: 1 titik" in output

    labels_by_id = {
        params[1]: params[0] for _, params in _updates(connection)
    }
    assert labels_by_id == {1: 0, 2: 0, 3: 0, 4: -1}
    assert len(_updates(connection)) == 4
    assert connection.commits == 1
    assert connection.closed is True


def test_main_prints_multiple_cluster_summaries(
    cluster_conflicts, monkeypatch, capsys
):
    connection = FakeConnection(
        [
            (1, -1.0, 101.0),
            (2, -1.00001, 101.00001),
            (3, -1.00002, 101.00002),
            (4, 0.0, 101.0),
            (5, 0.00001, 101.00001),
            (6, 0.00002, 101.00002),
        ]
    )

    _run(cluster_conflicts, monkeypatch, connection)

    output = capsys.readouterr().out
    assert "Cluster ditemukan: 2" in output
    assert "Titik noise (tidak terkluster): 0" in output
    assert "Cluster 0: 3 titik" in output
    assert "Cluster 1: 3 titik" in output
    assert {params[0] for _, params in _updates(connection)} == {0, 1}


def test_main_reports_all_points_as_noise(
    cluster_conflicts, monkeypatch, capsys
):
    connection = FakeConnection(
        [
            (1, -1.0, 101.0),
            (2, -2.0, 102.0),
        ]
    )

    _run(cluster_conflicts, monkeypatch, connection)

    output = capsys.readouterr().out
    assert "Cluster ditemukan: 0" in output
    assert "Titik noise (tidak terkluster): 2" in output
    assert "Cluster 0" not in output
    assert "Noise: 2 titik" in output
    assert {params[1]: params[0] for _, params in _updates(connection)} == {
        1: -1,
        2: -1,
    }


def test_main_does_not_print_noise_section_when_all_points_clustered(
    cluster_conflicts, monkeypatch, capsys
):
    connection = FakeConnection(
        [
            (1, -1.0, 101.0),
            (2, -1.00001, 101.00001),
            (3, -1.00002, 101.00002),
        ]
    )

    _run(cluster_conflicts, monkeypatch, connection)

    output = capsys.readouterr().out
    assert "Cluster ditemukan: 1" in output
    assert "Titik noise (tidak terkluster): 0" in output
    assert "Noise:" not in output
    assert {params[1]: params[0] for _, params in _updates(connection)} == {
        1: 0,
        2: 0,
        3: 0,
    }


def test_main_honors_eps_and_min_samples_arguments(
    cluster_conflicts, monkeypatch, capsys
):
    connection = FakeConnection(
        [
            (1, -1.0, 101.0),
            (2, -1.00001, 101.00001),
            (3, -1.00002, 101.00002),
        ]
    )

    _run(
        cluster_conflicts,
        monkeypatch,
        connection,
        argv=[
            "cluster_conflicts.py",
            "--eps-km",
            "0.01",
            "--min-samples",
            "2",
        ],
    )

    output = capsys.readouterr().out
    assert "Eps: 0.01 km" in output
    assert "Min samples: 2" in output
    assert "Cluster ditemukan: 1" in output
