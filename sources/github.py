"""
GitHub Trending 数据源
"""
import requests
import logging
from typing import List, Dict, Optional
from utils.retry import retry_on_failure

logger = logging.getLogger('aggregator')


class GitHubSource:
    """GitHub 热门仓库抓取"""

    def __init__(self, config: dict):
        self.config = config
        self.base_url = config['url']
        self.params = config.get('params', {})

    def fetch(self) -> Optional[List[Dict]]:
        """
        抓取 GitHub 热门仓库

        Returns:
            List[Dict]: 仓库列表，每个包含 name, stars, description 等字段
            None: 抓取失败时返回 None
        """
        return retry_on_failure(self._fetch_impl, max_retries=3, delay=2, fallback=None)

    def _fetch_impl(self) -> Optional[List[Dict]]:
        """实际的抓取逻辑"""
        response = requests.get(
            self.base_url,
            params=self.params,
            timeout=10,
            headers={'Accept': 'application/vnd.github.v3+json'}
        )
        response.raise_for_status()
        data = response.json()

        repos = []
        for item in data.get('items', []):
            repos.append({
                'name': item.get('full_name', 'Unknown'),
                'description': item.get('description', 'No description'),
                'stars': item.get('stargazers_count', 0),
                'language': item.get('language', 'Unknown'),
                'url': item.get('html_url', '')
            })

        return repos if repos else None

    def get_name(self) -> str:
        """返回数据源名称"""
        return "GitHub Trending"
