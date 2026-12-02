import pytest
from fastapi.testclient import TestClient

from initially_zero.app import app


@pytest.fixture
def client():
    return TestClient(app)
