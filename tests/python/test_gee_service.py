"""White box tests for scripts/gee_service/main.py.

Earth Engine and Google credentials are replaced with fakes. Tests cover
cache expiry, initialization branches, band selection failure, pixel class
lookup branches, and every FastAPI endpoint.
"""

from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient


def _fake_ee_for_tile(tile_url: str):
    remapped = MagicMock(name="remapped")
    remapped.getMapId.return_value = {
        "tile_fetcher": SimpleNamespace(url_format=tile_url)
    }
    remapped.toUint8.return_value = remapped

    classification = MagicMock(name="classification")
    classification.clip.return_value = classification
    classification.remap.return_value = remapped

    image = MagicMock(name="image")
    image.select.return_value = classification

    fake_ee = SimpleNamespace(
        Image=MagicMock(return_value=image),
        Geometry=SimpleNamespace(Rectangle=MagicMock()),
    )
    return fake_ee, image, classification, remapped


def _fake_ee_for_pixel(payload: dict):
    result = MagicMock(name="reduce_result")
    result.getInfo.return_value = payload

    classification = MagicMock(name="classification")
    classification.reduceRegion.return_value = result

    image = MagicMock(name="image")
    image.select.return_value = classification

    fake_ee = SimpleNamespace(
        Image=MagicMock(return_value=image),
        Geometry=SimpleNamespace(Point=MagicMock()),
        Reducer=SimpleNamespace(first=MagicMock()),
    )
    return fake_ee, classification


# ---------------------------------------------------------------------------
# init_ee
# ---------------------------------------------------------------------------


def test_init_ee_returns_early_when_already_initialized(gee_service, monkeypatch):
    monkeypatch.setattr(gee_service, "_ee_initialized", True)
    fake_ee = SimpleNamespace(Initialize=MagicMock())
    monkeypatch.setattr(gee_service, "ee", fake_ee)

    gee_service.init_ee()

    fake_ee.Initialize.assert_not_called()


def test_init_ee_raises_when_key_file_missing(gee_service, monkeypatch):
    monkeypatch.setattr(gee_service, "_ee_initialized", False)
    monkeypatch.setattr(gee_service.os.path, "exists", lambda path: False)

    with pytest.raises(RuntimeError, match="Service account key tidak ditemukan"):
        gee_service.init_ee()


def test_init_ee_initializes_credentials_once(gee_service, monkeypatch):
    monkeypatch.setattr(gee_service, "_ee_initialized", False)
    monkeypatch.setattr(gee_service.os.path, "exists", lambda path: True)

    credentials = object()
    account = SimpleNamespace(
        Credentials=SimpleNamespace(
            from_service_account_file=MagicMock(return_value=credentials)
        )
    )
    fake_ee = SimpleNamespace(Initialize=MagicMock())
    monkeypatch.setattr(gee_service, "service_account", account)
    monkeypatch.setattr(gee_service, "ee", fake_ee)

    gee_service.init_ee()

    assert gee_service._ee_initialized is True
    account.Credentials.from_service_account_file.assert_called_once()
    fake_ee.Initialize.assert_called_once_with(
        credentials=credentials,
        project=gee_service.GEE_PROJECT_ID,
    )

    gee_service.init_ee()
    account.Credentials.from_service_account_file.assert_called_once()


# ---------------------------------------------------------------------------
# tile URL cache
# ---------------------------------------------------------------------------


def test_get_cached_tile_url_returns_valid_entry(gee_service, monkeypatch):
    monkeypatch.setattr(gee_service, "time", SimpleNamespace(time=lambda: 1000.0))
    monkeypatch.setattr(
        gee_service, "_tile_cache", {2020: {"url": "https://tile", "expires": 2000.0}}
    )

    assert gee_service._get_cached_tile_url(2020) == "https://tile"


def test_get_cached_tile_url_returns_none_for_missing_year(gee_service, monkeypatch):
    monkeypatch.setattr(gee_service, "time", SimpleNamespace(time=lambda: 1000.0))
    monkeypatch.setattr(gee_service, "_tile_cache", {})

    assert gee_service._get_cached_tile_url(1999) is None


def test_get_cached_tile_url_returns_none_when_expired(gee_service, monkeypatch):
    monkeypatch.setattr(gee_service, "time", SimpleNamespace(time=lambda: 3000.0))
    monkeypatch.setattr(
        gee_service, "_tile_cache", {2020: {"url": "https://tile", "expires": 2000.0}}
    )

    assert gee_service._get_cached_tile_url(2020) is None


def test_set_cached_tile_url_stores_ttl(gee_service, monkeypatch):
    monkeypatch.setattr(gee_service, "time", SimpleNamespace(time=lambda: 500.0))
    monkeypatch.setattr(gee_service, "_tile_cache", {})

    gee_service._set_cached_tile_url(2024, "https://tile")

    assert gee_service._tile_cache[2024] == {
        "url": "https://tile",
        "expires": 500.0 + gee_service.CACHE_TTL,
    }


# ---------------------------------------------------------------------------
# get_mapbiomas_tile_url
# ---------------------------------------------------------------------------


def test_get_mapbiomas_tile_url_returns_cached_value(gee_service, monkeypatch):
    monkeypatch.setattr(
        gee_service,
        "_tile_cache",
        {2020: {"url": "https://cached", "expires": float("inf")}},
    )
    fake_ee, image, _, _ = _fake_ee_for_tile("https://baru")
    monkeypatch.setattr(gee_service, "ee", fake_ee)
    init_ee = MagicMock()
    monkeypatch.setattr(gee_service, "init_ee", init_ee)

    assert gee_service.get_mapbiomas_tile_url(2020) == "https://cached"
    init_ee.assert_not_called()
    image.select.assert_not_called()


def test_get_mapbiomas_tile_url_regenerates_expired_cache(gee_service, monkeypatch):
    fake_ee, _, _, _ = _fake_ee_for_tile("https://baru")
    monkeypatch.setattr(gee_service, "ee", fake_ee)
    monkeypatch.setattr(gee_service, "init_ee", MagicMock())
    monkeypatch.setattr(
        gee_service,
        "_tile_cache",
        {2020: {"url": "https://lama", "expires": 0.0}},
    )

    url = gee_service.get_mapbiomas_tile_url(2020)

    assert url == "https://baru"
    assert gee_service._tile_cache[2020]["url"] == "https://baru"


def test_get_mapbiomas_tile_url_rejects_unavailable_band(gee_service, monkeypatch):
    fake_ee, image, _, _ = _fake_ee_for_tile("https://baru")
    image.select.side_effect = Exception("band tidak ada")
    monkeypatch.setattr(gee_service, "ee", fake_ee)
    monkeypatch.setattr(gee_service, "init_ee", MagicMock())
    monkeypatch.setattr(gee_service, "_tile_cache", {})

    with pytest.raises(HTTPException) as error:
        gee_service.get_mapbiomas_tile_url(2030)

    assert error.value.status_code == 400
    assert "classification_2030" in error.value.detail


def test_get_mapbiomas_tile_url_builds_and_caches_tile(gee_service, monkeypatch):
    fake_ee, image, classification, remapped = _fake_ee_for_tile(
        "https://earthengine/{z}/{x}/{y}"
    )
    monkeypatch.setattr(gee_service, "ee", fake_ee)
    monkeypatch.setattr(gee_service, "init_ee", MagicMock())
    monkeypatch.setattr(gee_service, "_tile_cache", {})

    url = gee_service.get_mapbiomas_tile_url(2022)

    assert url == "https://earthengine/{z}/{x}/{y}"
    assert gee_service._tile_cache[2022]["url"] == url
    image.select.assert_called_once_with("classification_2022")
    fake_ee.Geometry.Rectangle.assert_called_once_with(gee_service.SUMATRA_BOUNDS)
    classification.clip.assert_called_once()
    classification.remap.assert_called_once()

    class_values = sorted(gee_service.MAPBIOMAS_CLASSES.keys())
    colors = [gee_service.MAPBIOMAS_CLASSES[value]["color"] for value in class_values]
    remapped.getMapId.assert_called_once_with(
        {"min": 0, "max": len(class_values) - 1, "palette": colors}
    )


# ---------------------------------------------------------------------------
# get_pixel_class
# ---------------------------------------------------------------------------


def test_get_pixel_class_returns_none_when_outside_coverage(
    gee_service, monkeypatch
):
    fake_ee, _ = _fake_ee_for_pixel({"classification_2024": None})
    monkeypatch.setattr(gee_service, "ee", fake_ee)
    monkeypatch.setattr(gee_service, "init_ee", MagicMock())

    assert gee_service.get_pixel_class(-2.0, 102.0, 2024) is None


def test_get_pixel_class_returns_unknown_for_unmapped_class(
    gee_service, monkeypatch
):
    fake_ee, _ = _fake_ee_for_pixel({"classification_2024": 999})
    monkeypatch.setattr(gee_service, "ee", fake_ee)
    monkeypatch.setattr(gee_service, "init_ee", MagicMock())

    assert gee_service.get_pixel_class(-2.0, 102.0, 2024) == {
        "class_id": 999,
        "label": "Tidak Diketahui",
        "tipe": "unknown",
    }


def test_get_pixel_class_returns_known_class(gee_service, monkeypatch):
    fake_ee, classification = _fake_ee_for_pixel({"classification_2020": 3})
    monkeypatch.setattr(gee_service, "ee", fake_ee)
    init_ee = MagicMock()
    monkeypatch.setattr(gee_service, "init_ee", init_ee)

    result = gee_service.get_pixel_class(-1.5, 101.0, 2020)

    assert result == {
        "class_id": 3,
        "label": "Formasi Hutan",
        "color": "#1f8d49",
        "tipe": "habitat",
    }
    init_ee.assert_called_once()
    classification.reduceRegion.assert_called_once()


# ---------------------------------------------------------------------------
# endpoints
# ---------------------------------------------------------------------------


@pytest.fixture
def client(gee_service):
    return TestClient(gee_service.app)


def test_root_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "running"
    assert "/tile-url" in body["endpoints"]


def test_available_years_endpoint(client):
    response = client.get("/available-years")

    assert response.status_code == 200
    body = response.json()
    assert body["years"] == list(range(1990, 2025))
    assert body["recommended"] == 2024


def test_legend_endpoint_is_sorted(client, gee_service):
    response = client.get("/legend")

    assert response.status_code == 200
    legend = response.json()["legend"]
    assert len(legend) == len(gee_service.MAPBIOMAS_CLASSES)
    assert [item["class_id"] for item in legend] == sorted(
        gee_service.MAPBIOMAS_CLASSES.keys()
    )
    assert legend[0] == {
        "class_id": 3,
        "label": "Formasi Hutan",
        "color": "#1f8d49",
        "tipe": "habitat",
    }


def test_tile_url_endpoint_success(client, gee_service, monkeypatch):
    monkeypatch.setattr(
        gee_service,
        "get_mapbiomas_tile_url",
        lambda year: f"https://tile/{year}",
    )

    response = client.get("/tile-url?year=2020")

    assert response.status_code == 200
    assert response.json() == {
        "tile_url": "https://tile/2020",
        "year": 2020,
        "attribution": "MapBiomas Indonesia Collection 4",
        "bounds": gee_service.SUMATRA_BOUNDS,
        "opacity_recommended": 0.7,
    }


@pytest.mark.parametrize("year", [1989, 2025])
def test_tile_url_endpoint_validates_year(client, year):
    response = client.get(f"/tile-url?year={year}")

    assert response.status_code == 422


def test_tile_url_endpoint_propagates_http_exception(
    client, gee_service, monkeypatch
):
    def failing(year):
        raise HTTPException(status_code=400, detail="band tidak tersedia")

    monkeypatch.setattr(gee_service, "get_mapbiomas_tile_url", failing)

    response = client.get("/tile-url?year=2020")

    assert response.status_code == 400
    assert response.json()["detail"] == "band tidak tersedia"


def test_tile_url_endpoint_wraps_generic_error(client, gee_service, monkeypatch):
    def failing(year):
        raise RuntimeError("gee mati")

    monkeypatch.setattr(gee_service, "get_mapbiomas_tile_url", failing)

    response = client.get("/tile-url?year=2020")

    assert response.status_code == 500
    assert "Gagal mengambil tile" in response.json()["detail"]


def test_pixel_class_endpoint_outside_coverage(client, gee_service, monkeypatch):
    monkeypatch.setattr(gee_service, "get_pixel_class", lambda lat, lng, year: None)

    response = client.get("/pixel-class?lat=-2.0&lng=102.0&year=2024")

    assert response.status_code == 200
    assert response.json() == {
        "class_id": None,
        "label": "Di luar cakupan",
        "tipe": "unknown",
    }


def test_pixel_class_endpoint_returns_result(client, gee_service, monkeypatch):
    payload = {"class_id": 3, "label": "Formasi Hutan", "tipe": "habitat"}
    monkeypatch.setattr(
        gee_service, "get_pixel_class", lambda lat, lng, year: payload
    )

    response = client.get("/pixel-class?lat=-2.0&lng=102.0&year=2024")

    assert response.status_code == 200
    assert response.json() == payload


@pytest.mark.parametrize("query", ["lat=11&lng=102", "lat=-2&lng=89"])
def test_pixel_class_endpoint_validates_coordinates(client, query):
    response = client.get(f"/pixel-class?{query}")

    assert response.status_code == 422


def test_pixel_class_endpoint_wraps_generic_error(
    client, gee_service, monkeypatch
):
    def failing(lat, lng, year):
        raise RuntimeError("gee mati")

    monkeypatch.setattr(gee_service, "get_pixel_class", failing)

    response = client.get("/pixel-class?lat=-2.0&lng=102.0&year=2024")

    assert response.status_code == 500
    assert "Gagal" in response.json()["detail"]


def test_pixel_class_batch_rejects_more_than_fifty_points(
    client, gee_service, monkeypatch
):
    coords = ";".join(f"-2.0,10{i}.0" for i in range(51))
    pixel_class = MagicMock()
    monkeypatch.setattr(gee_service, "get_pixel_class", pixel_class)

    response = client.get(f"/pixel-class-batch?coords={coords}")

    assert response.status_code == 400
    assert response.json()["detail"] == "Maksimal 50 titik per request"
    pixel_class.assert_not_called()


def test_pixel_class_batch_reports_malformed_pair(client, gee_service, monkeypatch):
    monkeypatch.setattr(
        gee_service,
        "get_pixel_class",
        lambda lat, lng, year: {"class_id": 3, "tipe": "habitat"},
    )

    response = client.get("/pixel-class-batch?coords=-2.0,102.0;rusak")

    assert response.status_code == 200
    results = response.json()["results"]
    assert results[0] == {
        "lat": -2.0,
        "lng": 102.0,
        "class_id": 3,
        "tipe": "habitat",
    }
    assert results[1]["error"] == "Format salah: rusak"


def test_pixel_class_batch_uses_fallback_when_point_outside_coverage(
    client, gee_service, monkeypatch
):
    monkeypatch.setattr(gee_service, "get_pixel_class", lambda lat, lng, year: None)

    response = client.get("/pixel-class-batch?coords=-2.0,102.0")

    assert response.status_code == 200
    assert response.json()["results"][0] == {
        "lat": -2.0,
        "lng": 102.0,
        "class_id": None,
        "tipe": "unknown",
    }


def test_pixel_class_batch_returns_all_results(client, gee_service, monkeypatch):
    calls = []

    def fake_pixel_class(lat, lng, year):
        calls.append((lat, lng, year))
        return {"class_id": 3, "label": "Formasi Hutan", "tipe": "habitat"}

    monkeypatch.setattr(gee_service, "get_pixel_class", fake_pixel_class)

    response = client.get(
        "/pixel-class-batch?coords=-2.0,102.0;-1.0,101.0&year=2020"
    )

    assert response.status_code == 200
    body = response.json()
    assert body["year"] == 2020
    assert len(body["results"]) == 2
    assert calls == [(-2.0, 102.0, 2020), (-1.0, 101.0, 2020)]


def test_pixel_class_batch_wraps_unexpected_error(client, gee_service, monkeypatch):
    def failing(lat, lng, year):
        raise RuntimeError("gee mati")

    monkeypatch.setattr(gee_service, "get_pixel_class", failing)

    response = client.get("/pixel-class-batch?coords=-2.0,102.0")

    assert response.status_code == 500
    assert "Gagal" in response.json()["detail"]
