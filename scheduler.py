"""
定时任务调度器
"""
import schedule
import time
import logging
from datetime import datetime
import config
from aggregator import Aggregator

logger = logging.getLogger('aggregator')


class Scheduler:
    """定时任务调度器"""

    def __init__(self):
        self.aggregator = Aggregator()
        self.is_running = False

    def job(self):
        """执行一次抓取任务"""
        logger.info("=" * 60)
        logger.info(f"定时任务触发: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        logger.info("=" * 60)

        try:
            results = self.aggregator.fetch_all()
            logger.info(f"任务完成: 成功 {results['summary']['success']}/{results['summary']['total']}")
        except Exception as e:
            logger.error(f"任务执行失败: {e}")

    def start(self):
        """启动调度器"""
        logger.info("=" * 60)
        logger.info("启动定时调度器")
        logger.info("=" * 60)
        logger.info(f"调度间隔: 每 {config.SCHEDULE_INTERVAL_MINUTES} 分钟")

        # 配置定时任务
        schedule.every(config.SCHEDULE_INTERVAL_MINUTES).minutes.do(self.job)

        # 启动时立即执行一次
        if config.SCHEDULE_RUN_ON_START:
            logger.info("启动时立即执行一次抓取")
            self.job()

        # 进入调度循环
        self.is_running = True
        logger.info("调度器已启动，等待下次执行...")

        try:
            while self.is_running:
                schedule.run_pending()
                time.sleep(1)
        except KeyboardInterrupt:
            logger.info("收到中断信号，停止调度器")
            self.stop()

    def stop(self):
        """停止调度器"""
        self.is_running = False
        logger.info("调度器已停止")


if __name__ == '__main__':
    scheduler = Scheduler()
    scheduler.start()
