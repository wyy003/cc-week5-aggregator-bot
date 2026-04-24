"""
RSS Feed 数据源
"""
import feedparser
import logging
from typing import List, Dict, Optional
from utils.retry import retry_on_failure

logger = logging.getLogger('aggregator')


class RSSSource:
    """RSS Feed 抓取"""

    def __init__(self, config: dict):
        self.config = config
        self.feed_url = config['url']
        self.max_items = config.get('max_items', 10)

    def fetch(self) -> Optional[List[Dict]]:
        """
        抓取 RSS Feed

        Returns:
            List[Dict]: 文章列表，每篇包含 title, link, published 等字段
            None: 抓取失败时返回 None
        """
        return retry_on_failure(self._fetch_impl, max_retries=3, delay=2, fallback=None)

    def _fetch_impl(self) -> Optional[List[Dict]]:
        """实际的抓取逻辑"""
        feed = feedparser.parse(self.feed_url)

        if feed.bozo:  # 解析错误
            raise Exception(f"RSS feed parse error: {feed.bozo_exception}")

        articles = []
        for entry in feed.entries[:self.max_items]:
            articles.append({
                'title': entry.get('title', 'No title'),
                'link': entry.get('link', ''),
                'published': entry.get('published', 'Unknown'),
                'summary': entry.get('summary', 'No summary')[:200]  # 限制摘要长度
            })

        return articles if articles else None

    def get_name(self) -> str:
        """返回数据源名称"""
        return "RSS Feed"
