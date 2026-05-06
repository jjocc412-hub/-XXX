from api.login_api import login_api


def test_login():
    res = login_api('test', '123456abc00')

    # ✅ 断言1：状态码
    assert res.status_code == 201

    # ✅ 断言2：业务字段
    data = res.json()
    assert 'id' in data