from common.request_util import send_request

BASE_URL = "https://jsonplaceholder.typicode.com"


def login_api(username, password):
    url = BASE_URL + '/posts'

    data = {
        'username': username,
        'password': password,
    }

    res = send_request(
        'POST',
        url,
        name="登录接口",
        json=data
    )

    return res   # ✅ 不要 .json()