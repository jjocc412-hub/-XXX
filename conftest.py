import json
import os

import pymysql
import pytest

from api.login_api import login_api
from api.order_api import create_order_api
from common.config import DB_CONFIG, is_db_configured
from common.logger import logger


@pytest.fixture(scope="session")
def login():
    logger.info("开始登录并获取 token")

    response = login_api("test", "123456")
    data = response.json()
    token = str(data.get("id"))

    logger.info(f"获取 token 成功: {token}")
    return token


@pytest.fixture
def headers(login):
    return {
        "Authorization": f"Bearer {login}"
    }


def load_data():
    base_dir = os.path.dirname(__file__)
    file_path = os.path.join(base_dir, "data", "order_data.json")

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


@pytest.fixture(params=load_data())
def order_id(headers, request):
    token = headers["Authorization"].split(" ")[1]
    response = create_order_api(token, request.param)
    data = response.json()
    return data.get("id")


@pytest.fixture(scope="function")
def db_client():
    if not is_db_configured():
        pytest.skip("未配置 DB_PASSWORD，跳过数据库测试")

    conn = pymysql.connect(
        **DB_CONFIG,
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=False
    )
    yield conn
    conn.rollback()
    conn.close()
