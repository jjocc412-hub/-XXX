from common.config import BASE_URL
from common.request_util import send_request


def login_api(username, password):
    url = BASE_URL + "/posts"

    data = {
        "username": username,
        "password": password,
    }

    return send_request(
        "POST",
        url,
        name="登录接口",
        json=data
    )
