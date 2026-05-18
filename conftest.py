import pytest
import pymysql
from api.login_api import login_api
from api.order_api import create_order_api
from common.logger import logger

# 👉 1. 登录
@pytest.fixture(scope="session")
def login():
    logger.info("开始登录获取 token")

    res = login_api('test', '123456')
    data = res.json()

    token = str(data.get('id'))

    logger.info(f"获取 token 成功: {token}")

    return token

# 👉 2. headers
@pytest.fixture
def headers(login):
    return {
        "Authorization": f"Bearer {login}"
    }


# 👉 3. 读取数据
import json
import os

def load_data():
    base_dir = os.path.dirname(__file__)
    file_path = os.path.join(base_dir, "data", "order_data.json")

    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


# 👉 4. 创建订单
@pytest.fixture(params=load_data())
def order_id(headers, request):
    token = headers["Authorization"].split(" ")[1]

    res = create_order_api(token, request.param)

    data = res.json()   # ✅ 必须加
    return data.get("id")

@pytest.fixture(scope="function")
def db_client():
    conn = pymysql.connect(
        host="127.0.0.1", port=3306,
        user="root", password="Ab081579",  # ⚠️ 替换密码
        database="test_db", charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=False
    )
    yield conn
    # 🔑 核心：测试结束自动回滚，数据不落地（面试必考点）
    conn.rollback()
    conn.close()

