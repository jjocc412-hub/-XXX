import pytest

from api.login_api import login_api


pytestmark = pytest.mark.api


def test_login():
    response = login_api("test", "123456abc00")

    assert response.status_code == 201

    data = response.json()
    assert "id" in data
