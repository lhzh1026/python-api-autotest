from apis.member_api import MemberApi
import pytest


@pytest.mark.smoke
@pytest.mark.regression
def test_member(get_token):
    token = get_token

    member_api = MemberApi(token)
    response = member_api.member(4)
    assert response.status_code == 200, f"接口错误，实际为{response.status_code}"
    data = response.json()
    assert data["code"] == "1", f"获取信息失败，实际为{data["code"]}"
    print("测试用例通过")
