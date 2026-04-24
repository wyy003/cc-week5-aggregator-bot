"""
多源聚合机器人主程序
"""
from datetime import datetime
from typing import Dict, List
import argparse
import config
from sources.hackernews import HackerNewsSource
from sources.github import GitHubSource
from sources.rss import RSSSource
from utils.logger import setup_logger

# 初始化日志
logger = setup_logger('aggregator', config.LOG_FILE, config.LOG_LEVEL)


class Aggregator:
    """数据聚合器"""

    def __init__(self):
        self.sources = []
        self._init_sources()
        logger.info(f"初始化聚合器，共 {len(self.sources)} 个数据源")

    def _init_sources(self):
        """初始化数据源"""
        # Hacker News
        if config.SOURCES['hackernews']['enabled']:
            self.sources.append(
                HackerNewsSource(config.SOURCES['hackernews'])
            )
            logger.info("已启用数据源: Hacker News")

        # GitHub
        if config.SOURCES['github']['enabled']:
            self.sources.append(
                GitHubSource(config.SOURCES['github'])
            )
            logger.info("已启用数据源: GitHub Trending")

        # RSS
        if config.SOURCES['rss']['enabled']:
            self.sources.append(
                RSSSource(config.SOURCES['rss'])
            )
            logger.info("已启用数据源: RSS Feed")

    def fetch_all(self) -> Dict[str, any]:
        """
        从所有数据源抓取数据

        Returns:
            Dict: 包含所有数据源的结果
        """
        results = {
            'timestamp': datetime.now().isoformat(),
            'sources': {},
            'summary': {
                'total': len(self.sources),
                'success': 0,
                'failed': 0
            }
        }

        logger.info("开始抓取所有数据源")

        for source in self.sources:
            source_name = source.get_name()
            logger.info(f"正在抓取: {source_name}")

            try:
                data = source.fetch()
                if data is not None:
                    results['sources'][source_name] = {
                        'status': 'success',
                        'count': len(data),
                        'data': data
                    }
                    results['summary']['success'] += 1
                    logger.info(f"✓ {source_name}: 成功抓取 {len(data)} 条数据")
                else:
                    results['sources'][source_name] = {
                        'status': 'failed',
                        'error': 'No data returned'
                    }
                    results['summary']['failed'] += 1
                    logger.warning(f"✗ {source_name}: 未返回数据")

            except Exception as e:
                results['sources'][source_name] = {
                    'status': 'error',
                    'error': str(e)
                }
                results['summary']['failed'] += 1
                logger.error(f"✗ {source_name}: 发生错误 - {e}")

        logger.info(f"抓取完成: 成功 {results['summary']['success']}/{results['summary']['total']}")
        return results

    def generate_report(self, results: Dict) -> str:
        """
        生成文本报告

        Args:
            results: fetch_all() 返回的结果

        Returns:
            str: 格式化的报告文本
        """
        report = []
        report.append("=" * 60)
        report.append("每日聚合报告")
        report.append("=" * 60)
        report.append(f"生成时间: {results['timestamp']}")
        report.append(f"数据源总数: {results['summary']['total']}")
        report.append(f"成功: {results['summary']['success']} | 失败: {results['summary']['failed']}")
        report.append("")

        for source_name, source_data in results['sources'].items():
            report.append("-" * 60)
            report.append(f"数据源: {source_name}")
            report.append("-" * 60)

            if source_data['status'] == 'success':
                report.append(f"状态: ✓ 成功")
                report.append(f"数据条数: {source_data['count']}")
                report.append("")

                # Hacker News 格式
                if source_name == "Hacker News":
                    for i, item in enumerate(source_data['data'], 1):
                        report.append(f"{i}. {item['title']}")
                        report.append(f"   分数: {item['score']} | 作者: {item['by']}")
                        report.append(f"   链接: {item['url']}")
                        report.append("")

                # GitHub 格式
                elif source_name == "GitHub Trending":
                    for i, item in enumerate(source_data['data'], 1):
                        report.append(f"{i}. {item['name']}")
                        report.append(f"   {item['description']}")
                        report.append(f"   ⭐ {item['stars']} | 链接: {item['url']}")
                        report.append("")
            else:
                report.append(f"状态: ✗ 失败")
                report.append(f"错误: {source_data.get('error', 'Unknown error')}")
                report.append("")

        report.append("=" * 60)
        return "\n".join(report)


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='多源聚合机器人')
    parser.add_argument('--schedule', action='store_true', help='启动定时调度模式')
    parser.add_argument('--once', action='store_true', help='执行一次抓取（默认）')
    args = parser.parse_args()

    # 定时调度模式
    if args.schedule:
        from scheduler import Scheduler
        scheduler = Scheduler()
        scheduler.start()
        return

    # 单次执行模式（默认）
    logger.info("=" * 60)
    logger.info("启动聚合机器人（单次执行）")
    logger.info("=" * 60)

    aggregator = Aggregator()
    results = aggregator.fetch_all()

    print("\n" + "=" * 60)
    print("抓取完成")
    print("=" * 60)
    print(f"成功: {results['summary']['success']}/{results['summary']['total']}")

    # 生成报告
    report = aggregator.generate_report(results)
    print("\n" + report)

    # 保存报告
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = f"{config.REPORT_DIR}/report_{timestamp}.txt"
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write(report)
    logger.info(f"报告已保存: {report_file}")
    print(f"\n报告已保存: {report_file}")


if __name__ == "__main__":
    main()
