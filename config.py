# 多环境域名配置
BASE_URLS = {
    "dev": "https://pcapi-xiaotuxian-front-devtest.itheima.net",
    "test": "https://pcapi-xiaotuxian-front-test.itheima.net",  # 示例
    "prod": "https://pcapi-xiaotuxian-front.itheima.net",  # 示例
}

# 当前使用的环境，可通过环境变量或改这里切换
CURRENT_ENV = "dev"
BASE_URL = BASE_URLS[CURRENT_ENV]
