import pytest

from common.request_util import send_request


pytestmark = pytest.mark.api


def test_demo():
    response = send_request("GET", "https://jsonplaceholder.typicode.com/posts/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1
