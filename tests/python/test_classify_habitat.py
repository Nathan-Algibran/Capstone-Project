"""White box tests for scripts/classify_habitat.py.

Network and database access are replaced with fakes. Tests cover the
pixel-class client, year selection branches, per-row update statements,
error recovery, and the main orchestration flow.
"""

from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest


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


def _selects(connection):
    return [
        (sql, params)
        for sql, params in connection.executed
        if sql.strip().upper().startswith("SELECT")
    ]


def test_get_pixel_class_calls_gee_endpoint(classify_habitat, monkeypatch):
    response = MagicMock(name="response")
    response.json.return_value = {"class_id": 3, "label": "Formasi Hutan"}
    requests = SimpleNamespace(get=MagicMock(return_value=response))
    monkeypatch.setattr(classify_habitat, "requests", requests)

    result = classify_habitat.get_pixel_class("http://gee", -1.5, 101.0, 2022)

    assert result == {"class_id": 3, "label": "Formasi Hutan"}
    requests.get.assert_called_once_with(
        "http://gee/pixel-class",
        params={"lat": -1.5, "lng": 101.0, "year": 2022},
        timeout=30,
    )
    response.raise_for_status.assert_called_once()


def test_classify_table_stops_when_no_rows(classify_habitat, monkeypatch, capsys):
    connection = FakeConnection([])
    pixel_class = MagicMock()
    monkeypatch.setattr(classify_habitat, "get_pixel_class", pixel_class)

    classify_habitat.classify_table(connection, "detections", "http://gee", 2022)

    output = capsys.readouterr().out
    assert "Semua data sudah terklasifikasi." in output
    assert _updates(connection) == []
    assert connection.commits == 0
    pixel_class.assert_not_called()


def test_classify_table_stops_when_conflict_table_has_no_rows(
    classify_habitat, monkeypatch, capsys
):
    connection = FakeConnection([])
    pixel_class = MagicMock()
    monkeypatch.setattr(classify_habitat, "get_pixel_class", pixel_class)

    classify_habitat.classify_table(
        connection, "conflict_incidents", "http://gee", 2022
    )

    output = capsys.readouterr().out
    assert "Semua data sudah terklasifikasi." in output
    assert _updates(connection) == []
    pixel_class.assert_not_called()


def test_classify_table_updates_detection_rows(classify_habitat, monkeypatch):
    connection = FakeConnection([(1, -1.5, 101.0, None)])
    pixel_class = MagicMock(
        return_value={"class_id": 3, "label": "Formasi Hutan", "tipe": "habitat"}
    )
    monkeypatch.setattr(classify_habitat, "get_pixel_class", pixel_class)
    monkeypatch.setattr(classify_habitat.time, "sleep", lambda seconds: None)

    classify_habitat.classify_table(connection, "detections", "http://gee", 2022)

    select_sql, _ = _selects(connection)[0]
    assert "FROM detections" in select_sql
    assert "land_class_id IS NULL" in select_sql

    update_sql, update_params = _updates(connection)[0]
    assert "UPDATE detections" in update_sql
    assert "tipe=%s" in update_sql
    assert update_params == (3, "Formasi Hutan", "habitat", 1)
    assert connection.commits == 1
    pixel_class.assert_called_once_with("http://gee", -1.5, 101.0, 2022)


def test_classify_table_selects_year_per_conflict_row(
    classify_habitat, monkeypatch
):
    connection = FakeConnection(
        [
            (1, -1.5, 101.0, 2020),
            (2, -1.5, 101.0, 2026),
            (3, -1.5, 101.0, None),
        ]
    )
    pixel_class = MagicMock(
        return_value={"class_id": 3, "label": "Formasi Hutan", "tipe": "habitat"}
    )
    monkeypatch.setattr(classify_habitat, "get_pixel_class", pixel_class)
    monkeypatch.setattr(classify_habitat.time, "sleep", lambda seconds: None)

    classify_habitat.classify_table(
        connection, "conflict_incidents", "http://gee", 2022
    )

    assert [call.args[3] for call in pixel_class.call_args_list] == [2020, 2024, 2022]

    select_sql, _ = _selects(connection)[0]
    assert "YEAR(tanggal)" in select_sql
    assert "FROM conflict_incidents" in select_sql

    for update_sql, update_params in _updates(connection):
        assert "UPDATE conflict_incidents" in update_sql
        assert "tipe=%s" not in update_sql
        assert update_params[0:2] == (3, "Formasi Hutan")
    assert connection.commits == 3


def test_classify_table_uses_fallback_for_year_before_1990(
    classify_habitat, monkeypatch
):
    connection = FakeConnection([(1, -1.5, 101.0, 1980)])
    pixel_class = MagicMock(
        return_value={"class_id": 3, "label": "Formasi Hutan", "tipe": "habitat"}
    )
    monkeypatch.setattr(classify_habitat, "get_pixel_class", pixel_class)
    monkeypatch.setattr(classify_habitat.time, "sleep", lambda seconds: None)

    classify_habitat.classify_table(
        connection, "conflict_incidents", "http://gee", 2022
    )

    pixel_class.assert_called_once_with("http://gee", -1.5, 101.0, 2022)


def test_classify_table_continues_after_conflict_row_error(
    classify_habitat, monkeypatch
):
    connection = FakeConnection(
        [
            (1, -1.5, 101.0, 2020),
            (2, -1.6, 101.1, 2020),
        ]
    )
    pixel_class = MagicMock(
        side_effect=[
            RuntimeError("timeout"),
            {"class_id": 3, "label": "Formasi Hutan", "tipe": "habitat"},
        ]
    )
    monkeypatch.setattr(classify_habitat, "get_pixel_class", pixel_class)
    monkeypatch.setattr(classify_habitat.time, "sleep", lambda seconds: None)

    classify_habitat.classify_table(
        connection, "conflict_incidents", "http://gee", 2022
    )

    assert pixel_class.call_count == 2
    assert len(_updates(connection)) == 1
    assert connection.commits == 1


def test_classify_table_continues_after_row_error(classify_habitat, monkeypatch):
    connection = FakeConnection(
        [
            (1, -1.5, 101.0, None),
            (2, -1.6, 101.1, None),
        ]
    )
    pixel_class = MagicMock(
        side_effect=[
            RuntimeError("timeout"),
            {"class_id": 3, "label": "Formasi Hutan", "tipe": "habitat"},
        ]
    )
    monkeypatch.setattr(classify_habitat, "get_pixel_class", pixel_class)
    monkeypatch.setattr(classify_habitat.time, "sleep", lambda seconds: None)

    classify_habitat.classify_table(connection, "detections", "http://gee", 2022)

    assert pixel_class.call_count == 2
    assert len(_updates(connection)) == 1
    assert connection.commits == 1


def test_main_exits_when_gee_service_unreachable(
    classify_habitat, monkeypatch, capsys
):
    requests = SimpleNamespace(get=MagicMock(side_effect=RuntimeError("connection")))
    monkeypatch.setattr(classify_habitat, "requests", requests)
    monkeypatch.setattr(classify_habitat.sys, "argv", ["classify_habitat.py"])
    connect = MagicMock()
    monkeypatch.setattr(classify_habitat.pymysql, "connect", connect)

    with pytest.raises(SystemExit) as error:
        classify_habitat.main()

    assert error.value.code == 1
    assert "GAGAL terhubung ke GEE Service" in capsys.readouterr().out
    connect.assert_not_called()


def test_main_classifies_both_tables_and_closes_connection(
    classify_habitat, monkeypatch
):
    response = MagicMock(name="response")
    requests = SimpleNamespace(get=MagicMock(return_value=response))
    monkeypatch.setattr(classify_habitat, "requests", requests)
    monkeypatch.setattr(classify_habitat.sys, "argv", ["classify_habitat.py"])

    connection = FakeConnection([])
    monkeypatch.setattr(
        classify_habitat.pymysql, "connect", MagicMock(return_value=connection)
    )
    classify_table = MagicMock()
    monkeypatch.setattr(classify_habitat, "classify_table", classify_table)

    classify_habitat.main()

    requests.get.assert_called_once_with("http://127.0.0.1:8002/", timeout=5)
    response.raise_for_status.assert_called_once()
    assert [
        (call.args[1], call.args[3]) for call in classify_table.call_args_list
    ] == [("detections", 2022), ("conflict_incidents", 2022)]
    assert connection.closed is True


def test_main_honors_cli_arguments(classify_habitat, monkeypatch):
    requests = SimpleNamespace(get=MagicMock(return_value=MagicMock()))
    monkeypatch.setattr(classify_habitat, "requests", requests)
    monkeypatch.setattr(
        classify_habitat.sys,
        "argv",
        ["classify_habitat.py", "--year", "2020", "--gee-url", "http://gee:9000"],
    )

    connection = FakeConnection([])
    monkeypatch.setattr(
        classify_habitat.pymysql, "connect", MagicMock(return_value=connection)
    )
    classify_table = MagicMock()
    monkeypatch.setattr(classify_habitat, "classify_table", classify_table)

    classify_habitat.main()

    requests.get.assert_called_once_with("http://gee:9000/", timeout=5)
    assert [
        (call.args[2], call.args[3]) for call in classify_table.call_args_list
    ] == [
        ("http://gee:9000", 2020),
        ("http://gee:9000", 2020),
    ]
