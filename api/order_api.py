from common.config import BASE_URL
from common.request_util import send_request


def create_order_api(token, data):
    url = BASE_URL + "/posts"

    headers = {
        "Authorization": f"Bearer {token}",
    }

    return send_request(
        "POST",
        url,
        name="创建订单接口",
        json=data,
        headers=headers
    )


def get_order_api(order_id, token):
    url = BASE_URL + f"/posts/{order_id}"

    headers = {
        "Authorization": f"Bearer {token}"
    }

    return send_request(
        "GET",
        url,
        name="查询订单接口",
        headers=headers
    )
