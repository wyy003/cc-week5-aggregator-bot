"""
容错和重试工具
"""
import time
import logging
from typing import Callable, Any, Optional

logger = logging.getLogger('aggregator')


def retry_on_failure(
    func: Callable,
    max_retries: int = 3,
    delay: int = 2,
    timeout: int = 10,
    fallback: Any = None
) -> Any:
    """
    带重试的函数执行器

    Args:
        func: 要执行的函数
        max_retries: 最大重试次数
        delay: 重试间隔（秒）
        timeout: 超时时间（秒）
        fallback: 失败时的降级返回值

    Returns:
        函数执行结果，失败时返回 fallback
    """
    for attempt in range(1, max_retries + 1):
        try:
            logger.debug(f"尝试执行 {func.__name__} (第 {attempt}/{max_retries} 次)")
            result = func()
            return result

        except Exception as e:
            logger.warning(f"{func.__name__} 第 {attempt} 次尝试失败: {e}")

            if attempt < max_retries:
                logger.info(f"等待 {delay} 秒后重试...")
                time.sleep(delay)
            else:
                logger.error(f"{func.__name__} 达到最大重试次数，返回降级值")
                return fallback

    return fallback
