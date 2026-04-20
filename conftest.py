#fixture核心
import pytest
from api.login_api import login_api
from api.order_api import create_order_api

#1.登录
@pytest.fixture(scope="session")
def login():
    res = login_api('test','123456')
    token = str(res.get('id'))
    return token
# 👉 2. headers
@pytest.fixture
def headers(login):
    return {
        "Authorization": f"Bearer {login}"
    }
# 👉 3. 创建订单
import json
import os

def load_data():
    base_dir = os.path.dirname(__file__)  # 当前文件目录
    file_path = os.path.join(base_dir, "data", "order_data.json")

    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)
@pytest.fixture(params=load_data())

def order_id(headers, request):
    token = headers["Authorization"].split(" ")[1]

    res = create_order_api(token,request.param)
    return res.get("id")
