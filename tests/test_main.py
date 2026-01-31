import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert "日文翻譯工具" in response.text

def test_translation_endpoint():
    response = client.post("/translate", data={"text": "こんにちは"})
    assert response.status_code == 200
    assert "こんにちは" in response.text

def test_app_import():
    """Test that the app imports correctly"""
    from main import app
    assert app is not None
    assert hasattr(app, 'routes')