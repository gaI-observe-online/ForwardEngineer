"""D9 Forward Engineer — Tests."""
from __future__ import annotations
import pytest
from fastapi.testclient import TestClient
from d9_engineer.main import create_app
from d9_engineer.domain.code_logic import CodeGenerator, APIDesigner, ForwardEngineer
from d9_engineer.domain.code_models import CodeRequest, APIDesignRequest

@pytest.fixture
def app():
    return create_app()

@pytest.fixture
def client(app):
    return TestClient(app)

class TestHealth:
    def test_health(self, client):
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "pass"

    def test_ready(self, client):
        response = client.get("/ready")
        assert response.status_code == 200

class TestCodeGeneration:
    def test_generate_python(self, client):
        payload = {
            "request_id": "req-001",
            "description": "Generate a function to calculate fibonacci",
            "language": "python",
            "include_tests": True,
            "security_harden": True
        }
        response = client.post("/api/v1/code/generate", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert data["language"] == "python"
        assert "def" in data["code"]
        assert data["tests"] is not None

    def test_generate_javascript(self, client):
        payload = {
            "request_id": "req-002",
            "description": "Generate a function to validate email",
            "language": "javascript",
            "include_tests": True
        }
        response = client.post("/api/v1/code/generate", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert data["language"] == "javascript"
        assert "function" in data["code"]

class TestAPIDesign:
    def test_design_api(self, client):
        payload = {
            "request_id": "req-003",
            "service_name": "UserService",
            "endpoints": [
                {"path": "/users", "method": "get", "summary": "List users"},
                {"path": "/users", "method": "post", "summary": "Create user"}
            ],
            "style": "rest"
        }
        response = client.post("/api/v1/api/design", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert "open_api_spec" in data
        assert "openapi: 3.0.0" in data["open_api_spec"]

    def test_list_languages(self, client):
        response = client.get("/api/v1/languages")
        assert response.status_code == 200
        data = response.json()
        assert "python" in data
        assert "javascript" in data

class TestDomainLogic:
    def test_code_generator(self):
        generator = CodeGenerator()
        request = CodeRequest(
            request_id="test-001",
            description="Calculate fibonacci",
            language="python",
            include_tests=True,
            security_harden=True
        )
        result = generator.generate(request)
        assert result.language == "python"
        assert "def" in result.code
        assert result.tests is not None
        assert len(result.security_notes) > 0

    def test_api_designer(self):
        designer = APIDesigner()
        request = APIDesignRequest(
            request_id="test-002",
            service_name="TestService",
            endpoints=[{"path": "/test", "method": "get", "summary": "Test"}]
        )
        result = designer.design(request)
        assert result.request_id == "test-002"
        assert "openapi: 3.0.0" in result.open_api_spec

    def test_forward_engineer(self):
        engineer = ForwardEngineer()
        request = CodeRequest(
            request_id="test-003",
            description="Hello world",
            language="go",
            include_tests=False,
            security_harden=False
        )
        result = engineer.generate_code(request)
        assert result.language == "go"
        assert "func" in result.code
