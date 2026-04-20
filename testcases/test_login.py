from api.login_api import login_api

def test_login():
    response = login_api('test', '123456abc00')
    print(response)

    assert 'id' in response
