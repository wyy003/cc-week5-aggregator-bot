# 多源聚合机器人

Week 5 项目：自动化数据聚合系统

## 功能特性

- 🔄 多数据源支持（Hacker News、GitHub Trending、RSS Feed）
- 📝 完整日志系统（控制台 + 文件）
- 🔁 容错和重试机制（最多 3 次，延迟 2 秒）
- ⏰ 定时任务调度（每日定时或间隔执行）
- 🐳 Docker 容器化部署

## 快速开始

### 本地运行

```bash
# 安装依赖
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 单次执行
python aggregator.py --once

# 定时调度（每天 09:00）
python aggregator.py --schedule
```

### Docker 运行

```bash
# 构建镜像
docker build -t aggregator-bot .

# 运行容器（定时调度模式）
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止容器
docker-compose down
```

## 配置说明

编辑 `config.py` 修改配置：

- `SCHEDULE_ENABLED`: 是否启用定时调度
- `SCHEDULE_TIME`: 每日执行时间（格式：HH:MM）
- `SCHEDULE_INTERVAL`: 间隔执行（分钟）
- `RETRY_MAX_ATTEMPTS`: 最大重试次数
- `RETRY_DELAY`: 重试延迟（秒）

## 项目结构

```
cc-week5-aggregator-bot/
├── aggregator.py          # 主程序
├── config.py              # 配置文件
├── scheduler.py           # 调度器
├── sources/               # 数据源模块
│   ├── hackernews.py
│   ├── github.py
│   └── rss.py
├── utils/                 # 工具模块
│   ├── logger.py          # 日志系统
│   └── retry.py           # 重试装饰器
├── logs/                  # 日志目录
├── reports/               # 报告目录
├── Dockerfile             # Docker 配置
├── docker-compose.yml     # Docker Compose 配置
└── requirements.txt       # 依赖包
```

## 输出示例

每次执行生成报告文件：`reports/report_YYYYMMDD_HHMMSS.txt`

```
聚合报告
生成时间: 2026-04-24 21:06:34

=== Hacker News (10 条) ===
1. 示例标题
   https://example.com

=== GitHub Trending (10 条) ===
1. user/repo - 描述
   https://github.com/user/repo

=== RSS Feed (10 条) ===
1. 文章标题
   https://example.com/article
```
