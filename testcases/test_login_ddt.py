import pytest
from apis.login_api import LoginApi
from utils.excel_util import read_excel

# 读根目录的 Excel
test_data = read_excel("login_data.xlsx")
print("读出来的Excel数据：", test_data)  # 加上这行

params = []
for case in test_data:
    marks = [pytest.mark.regression]
    if case["level"] == "P0":
        marks.append(pytest.mark.smoke)
    params.append(pytest.param(case, marks=marks))


@pytest.mark.parametrize("case", params)
def test_login_ddt(case):
    print(f"\n--- 正在执行: {case['case_name']} ---")

    api = LoginApi()
    response = api.login(case["account"], case["password"])

    # 先打印看一眼真实返回，方便核对预期码
    print("真实返回状态码:", response.status_code)
    print("真实返回内容:", response.text)

    # 1. 先断言 HTTP 状态码符合预期
    actual_status = str(response.status_code)
    expect_status = str(case["expect_status"])
    assert (
        actual_status == expect_status
    ), f"❌ {case['case_name']} 状态码不符：预期 {expect_status}，实际 {actual_status}"

    # 2. 如果预期是成功（expect_status == "200"），再断言业务 code
    if expect_status == "200":
        data = response.json()
        actual_code = str(data.get("code"))
        expect_code = str(case["expect_code"])
        assert actual_code == expect_code, f"❌ {case['case_name']} 业务码不符"

    print(f"✅ {case['case_name']} 通过！")
