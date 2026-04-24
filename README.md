# Week 5 - 多源聚合机器人

## 项目目标
构建一个自动化聚合机器人，从多个数据源抓取信息并生成每日报告。

## 功能需求
1. **多源数据抓取**：支持至少 3 个数据源
2. **容错处理**：单个源失败不影响整体运行
3. **定时任务**：每天自动执行
4. **日志记录**：完整的运行日志和错误追踪
5. **报告生成**：汇总数据并生成可读报告

## 技术栈
- Python 3.x
- requests（HTTP 请求）
- schedule（定时任务）
- logging（日志系统）

## 项目结构
```
cc-week5-aggregator-bot/
├── README.md
├── requirements.txt
├── config.py           # 配置文件
├── aggregator.py       # 主程序
├── sources/            # 数据源模块
│   ├── __init__.py
│   ├── source_a.py
│   ├── source_b.py
│   └── source_c.py
├── utils/              # 工具函数
│   ├── __init__.py
│   ├── logger.py
│   └── reporter.py
├── logs/               # 日志目录
└── reports/            # 报告输出目录
```

## 开发计划
- **Day 1**：项目搭建 + 第一个数据源
- **Day 2**：添加更多数据源 + 容错机制
- **Day 3**：定时任务 + 日志系统
- **Day 4**：报告生成 + 本地测试
- **Day 5**：VPS 部署 + 24 小时运行验证
