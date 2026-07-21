from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_live() -> None:
    response = client.get("/health/live")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_request_and_correlation_ids_echoed() -> None:
    response = client.get(
        "/health/live",
        headers={"X-Request-ID": "req-123", "X-Correlation-ID": "corr-456"},
    )
    assert response.headers["X-Request-ID"] == "req-123"
    assert response.headers["X-Correlation-ID"] == "corr-456"


def test_api_v1_root() -> None:
    response = client.get("/api/v1")
    assert response.status_code == 200
    body = response.json()
    assert body["version"] == "v1"


def test_validation_error_shape() -> None:
    # Hit a non-existent method path that still exercises framework; use OpenAPI fake
    # Prefer forcing validation via query on a future endpoint — for now ensure 404 shape.
    response = client.get("/does-not-exist")
    assert response.status_code == 404
    body = response.json()
    assert "code" in body
    assert "message" in body
    assert "request_id" in body
    assert "details" in body
