"""
GitHub Trending 数据源
"""
import requests
from typing import List, Dict, Optional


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
        try:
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

            return repos

        except requests.RequestException as e:
            print(f"Error fetching GitHub: {e}")
            return None
        except Exception as e:
            print(f"Unexpected error: {e}")
            return None

    def get_name(self) -> str:
        """返回数据源名称"""
        return "GitHub Trending"
