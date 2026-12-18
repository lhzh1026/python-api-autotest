import pytest
from apis.order_api import OrderApi
from utils.excel_util import read_excel

order_data = read_excel("order_data.xlsx")
params = []

for case in order_data:
    marks = [pytest.mark.regression]
    if case["level"] == "P0":
        marks.append(pytest.mark.smoke)
    params.append(pytest.param(case, marks=marks))


@pytest.mark.parametrize("case", params)
def test_order_ddt(case, get_token):
    order_api = OrderApi(get_token)
    response = order_api.get_order_list(
        case["orderState"], case["page"], case["pageSize"]
    )

    actual_status = str(response.status_code)
    expect_status = str(case["expect_status"])
    assert (
        actual_status == expect_status
    ), f"状态码不符，预期{expect_status} 实际{actual_status}"

    data = response.json()
    actual_code = str(data.get("code"))
    expect_code = str(case["expect_code"])

    assert actual_code == expect_code, "业务码不符"
    print(f"{case['case_name']}通过")
