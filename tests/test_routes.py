"""Tests for the Flask HTTP routes."""
import app as app_module

from conftest import image_upload


def test_index_renders(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert b"<html" in resp.data.lower()


def test_health_reports_model_and_readiness(client, monkeypatch):
    monkeypatch.setattr(app_module, "client", None)
    resp = client.get("/health")
    assert resp.status_code == 200
    body = resp.get_json()
    assert body["status"] == "ok"
    assert body["model"] == app_module.MODEL
    assert body["ai_ready"] is False


def test_health_ai_ready_true_when_client_present(client, with_ai):
    body = client.get("/health").get_json()
    assert body["ai_ready"] is True


def test_analyze_without_key_returns_503(client, monkeypatch):
    monkeypatch.setattr(app_module, "client", None)
    resp = client.post("/analyze", data=image_upload())
    assert resp.status_code == 503
    assert "GROQ_API_KEY" in resp.get_json()["error"]


def test_analyze_missing_image_returns_400(client, with_ai):
    resp = client.post("/analyze", data={})
    assert resp.status_code == 400
    assert resp.get_json()["error"] == "No image provided"


def test_analyze_empty_file_returns_400(client, with_ai):
    resp = client.post("/analyze", data=image_upload(data=b""))
    assert resp.status_code == 400
    assert "empty" in resp.get_json()["error"].lower()


def test_analyze_oversized_returns_413(client, with_ai, monkeypatch):
    monkeypatch.setattr(app_module, "MAX_IMAGE_BYTES", 4)
    resp = client.post("/analyze", data=image_upload(data=b"way-too-big"))
    assert resp.status_code == 413
    assert "too large" in resp.get_json()["error"].lower()


def test_analyze_happy_path_returns_verdict(client, with_ai):
    resp = client.post("/analyze", data=image_upload())
    assert resp.status_code == 200
    body = resp.get_json()
    assert body["is_edible"] is True
    assert body["verdict"] == "Yay! 🎉"
    assert body["description"] == "A ripe apple."
    # The image should have been forwarded to the model exactly once.
    assert len(with_ai.calls) == 1
    assert with_ai.calls[0]["model"] == app_module.MODEL


def test_analyze_forwards_image_as_data_url(client, with_ai):
    client.post("/analyze", data=image_upload())
    content = with_ai.calls[0]["messages"][0]["content"]
    image_part = next(p for p in content if p["type"] == "image_url")
    assert image_part["image_url"]["url"].startswith("data:image/jpeg;base64,")


def test_analyze_surfaces_upstream_error_as_500(client, monkeypatch):
    class Boom:
        class chat:
            class completions:
                @staticmethod
                def create(**kwargs):
                    raise RuntimeError("groq exploded")

    monkeypatch.setattr(app_module, "client", Boom())
    resp = client.post("/analyze", data=image_upload())
    assert resp.status_code == 500
    assert "groq exploded" in resp.get_json()["error"]
