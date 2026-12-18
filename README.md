# 电商接口自动化测试框架

基于 **Python + Pytest + Requests + OpenPyXL** 搭建的接口自动化测试框架，覆盖登录、订单、会员（猜你喜欢）等核心接口。

## 技术栈
- Python 3.x
- Pytest
- Requests
- OpenPyXL（Excel 数据驱动）
- pytest-html（测试报告）

## 目录结构
```text
Python_AutoTest/
├── apis/                 # 接口封装层（API Object）
│   ├── login_api.py
│   ├── member_api.py
│   └── order_api.py
├── testcases/            # 测试用例层
│   ├── test_login_case.py
│   ├── test_login_ddt.py
│   ├── test_member_case.py
│   └── test_order_ddt.py
├── utils/
│   └── excel_util.py     # Excel 读取与清洗工具
├── config.py             # 多环境 BASE_URL 配置
├── conftest.py           # 全局 fixture：自动登录获取 Token
├── login_data.xlsx       # 登录测试数据
├── order_data.xlsx       # 订单测试数据
├── pytest.ini            # pytest 全局配置与 markers
└── requirements.txt      # 依赖清单
```
