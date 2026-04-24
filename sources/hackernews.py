"""
Hacker News 数据源
"""
import requests
import logging
from typing import List, Dict, Optional
from utils.retry import retry_on_failure

logger = logging.getLogger('aggregator')


class HackerNewsSource:
    """Hacker News 头条抓取"""

    def __init__(self, config: dict):
        self.config = config
        self.base_url = config['url']
        self.item_url = config['item_url']
        self.max_items = config.get('max_items', 10)

    def fetch(self) -> Optional[List[Dict]]:
        """
        抓取 Hacker News 头条

        Returns:
            List[Dict]: 新闻列表，每条包含 title, url, score 等字段
            None: 抓取失败时返回 None
        """
        return retry_on_failure(self._fetch_impl, max_retries=3, delay=2, fallback=None)

    def _fetch_impl(self) -> Optional[List[Dict]]:
        """实际的抓取逻辑"""
        # 获取头条 ID 列表
        response = requests.get(self.base_url, timeout=10)
        response.raise_for_status()
        story_ids = response.json()[:self.max_items]

        # 获取每条新闻的详细信息
        stories = []
        for story_id in story_ids:
            try:
                item_response = requests.get(
                    self.item_url.format(story_id),
                    timeout=10
                )
                item_response.raise_for_status()
                item = item_response.json()

                if item and item.get('type') == 'story':
                    stories.append({
                        'title': item.get('title', 'No title'),
                        'url': item.get('url', f"https://news.ycombinator.com/item?id={story_id}"),
                        'score': item.get('score', 0),
                        'by': item.get('by', 'unknown'),
                        'time': item.get('time', 0)
                    })
            except Exception as e:
                logger.debug(f"Error fetching story {story_id}: {e}")
                continue

        return stories if stories else None

    def get_name(self) -> str:
        """返回数据源名称"""
        return "Hacker News"
