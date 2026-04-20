from common.request_util import send_request

BASE_URL = "https://jsonplaceholder.typicode.com"

def create_order_api(token,data):
    url = BASE_URL + '/posts'
    headers = {
        'Authorization': 'Bearer ' + token,
    }



    res = send_request("POST", url, json=data, headers=headers)

    return res.json()

def get_order_api(order_id, token):
    url = BASE_URL + f"/posts/{order_id}"

    headers = {
        "Authorization": f"Bearer {token}"
    }

    res = send_request("GET", url, headers=headers)

    print("真实返回:", res.text)

    return res.json() if res.text else {}