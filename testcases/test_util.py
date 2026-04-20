from common.request_util import send_request

def test_demo():
    res = send_request("GET", "https://jsonplaceholder.typicode.com/posts/1")
    print(res.json())