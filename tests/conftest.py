"""Shared pytest fixtures for the Edible Checker test suite."""
import io
import types

import pytest

import app as app_module


class _FakeCompletions:
    """Stand-in for ``client.chat.completions`` that echoes a canned reply."""

    def __init__(self, reply):
        self._reply = reply
        self.calls = []

    def create(self, **kwargs):
        self.calls.append(kwargs)
        message = types.SimpleNamespace(content=self._reply)
        choice = types.SimpleNamespace(message=message)
        return types.SimpleNamespace(choices=[choice])


class FakeGroqClient:
    """Minimal object shaped like the Groq client the route expects."""

    def __init__(self, reply="EDIBLE: Yes\nDESCRIPTION: A ripe apple."):
        self.chat = types.SimpleNamespace(completions=_FakeCompletions(reply))

    @property
    def calls(self):
        return self.chat.completions.calls


@pytest.fixture
def flask_app():
    app_module.app.config.update(TESTING=True)
    return app_module.app


@pytest.fixture
def client(flask_app):
    return flask_app.test_client()


@pytest.fixture
def with_ai(monkeypatch):
    """Wire a fake AI client into the app and hand it back to the test."""
    fake = FakeGroqClient()
    monkeypatch.setattr(app_module, "client", fake)
    return fake


def image_upload(data=b"\xff\xd8\xff\xe0fake-jpeg-bytes", filename="pic.jpg"):
    """Build the multipart payload the /analyze route reads from."""
    return {"image": (io.BytesIO(data), filename)}
