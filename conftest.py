import pytest
from apis.login_api import LoginApi


@pytest.fixture(scope="session")
def get_token():
    print("\n 正在执行全局前置：获取Token...")

    api = LoginApi()
    response = api.login("xiaotuxian001", "123456")

    data = response.json()
    token = data["result"]["token"]

    yield token
    print("\n 测试全部结束，执行清理工作...")
