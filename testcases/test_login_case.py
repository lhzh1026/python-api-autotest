import pytest
from apis.login_api import LoginApi

api = LoginApi()


@pytest.mark.smoke
@pytest.mark.regression
def test_login_success():

    #     print(f"登录返回的数据:{res_data}")
    #     assert res_data["code"] == "1", "登录失败"
    #     assert "token" in res_data["result"], "没有返回token"

    # def test_login_fail_password():
    #     res_data = api.login("xiaotuxian001", "error_pwd")
    #     assert res_data["code"] != "1", "错误密码居然登录成功了"
    #     print("错误密码拦截成功")

    response = api.login("xiaotuxian001", "123456")

    if response.status_code == 200:
        data = response.json()
        assert data["code"] == "1"
    else:
        assert False, f"接口报错了，状态码：{response.status_code}"
