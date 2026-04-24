"""
配置文件
"""

# 数据源配置
SOURCES = {
    'hackernews': {
        'enabled': True,
        'url': 'https://hacker-news.firebaseio.com/v0/topstories.json',
        'item_url': 'https://hacker-news.firebaseio.com/v0/item/{}.json',
        'max_items': 10
    },
    'github': {
        'enabled': True,
        'url': 'https://api.github.com/search/repositories',
        'params': {
            'q': 'stars:>1000',
            'sort': 'stars',
            'order': 'desc',
            'per_page': 10
        }
    },
    'rss': {
        'enabled': True,
        'url': 'https://hnrss.org/frontpage',  # Hacker News RSS
        'max_items': 10
    }
}

# 超时设置（秒）
REQUEST_TIMEOUT = 10

# 重试配置
MAX_RETRIES = 3
RETRY_DELAY = 2

# 日志配置
LOG_LEVEL = 'INFO'
LOG_FILE = 'logs/aggregator.log'

# 报告配置
REPORT_DIR = 'reports'
REPORT_FORMAT = 'txt'  # 可选: txt, json, html

# 调度配置
SCHEDULE_ENABLED = True
SCHEDULE_INTERVAL_MINUTES = 60  # 每 60 分钟抓取一次
SCHEDULE_RUN_ON_START = True  # 启动时立即执行一次
