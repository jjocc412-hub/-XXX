from common.request_util import send_request

BASE_URL = "https://jsonplaceholder.typicode.com"


def create_order_api(token, data):
    url = BASE_URL + '/posts'

    headers = {
        'Authorization': f'Bearer {token}',
    }

    res = send_request(
        "POST",
        url,
        name="创建订单接口",
        json=data,
        headers=headers
    )

    return res   # ✅ 不要 .json()


def get_order_api(order_id, token):
    url = BASE_URL + f"/posts/{order_id}"

    headers = {
        "Authorization": f"Bearer {token}"
    }

    res = send_request(
        "GET",
        url,
        name="查询订单接口",
        headers=headers
    )

    return res   # ✅ 不要 .json()