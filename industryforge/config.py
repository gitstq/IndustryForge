"""
配置管理模块
Configuration management for IndustryForge preferences and settings.
"""

import os
import json
from pathlib import Path
from typing import Dict, List, Optional, Any


class Config:
    """IndustryForge 配置管理类，负责加载和保存用户偏好设置。"""

    DEFAULT_CONFIG = {
        "version": "1.0.0",
        "default_output_dir": "./output",
        "favorite_templates": [],
        "recent_projects": [],
        "max_recent_projects": 10,
        "author_name": "",
        "author_email": "",
        "default_license": "MIT",
        "default_python_version": "3.8",
        "include_docker": True,
        "include_tests": True,
        "include_docs": True,
        "include_ci": False,
        "color_output": True,
    }

    def __init__(self, config_path: Optional[str] = None) -> None:
        """
        初始化配置管理器。

        Args:
            config_path: 配置文件路径，默认为 ~/.industryforge/config.json
        """
        if config_path:
            self._config_path = Path(config_path)
        else:
            config_dir = Path.home() / ".industryforge"
            self._config_path = config_dir / "config.json"
        self._data: Dict[str, Any] = {}
        self.load()

    def load(self) -> bool:
        """
        从文件加载配置。

        Returns:
            是否成功加载
        """
        if not self._config_path.exists():
            self._data = dict(self.DEFAULT_CONFIG)
            return True
        try:
            content = self._config_path.read_text(encoding="utf-8")
            saved = json.loads(content)
            self._data = {**self.DEFAULT_CONFIG, **saved}
            return True
        except (json.JSONDecodeError, OSError) as e:
            self._data = dict(self.DEFAULT_CONFIG)
            return False

    def save(self) -> bool:
        """
        保存配置到文件。

        Returns:
            是否成功保存
        """
        try:
            self._config_path.parent.mkdir(parents=True, exist_ok=True)
            content = json.dumps(self._data, indent=2, ensure_ascii=False)
            self._config_path.write_text(content, encoding="utf-8")
            return True
        except OSError:
            return False

    def get(self, key: str, default: Any = None) -> Any:
        """
        获取配置值。

        Args:
            key: 配置键
            default: 默认值

        Returns:
            配置值
        """
        return self._data.get(key, default)

    def set(self, key: str, value: Any) -> None:
        """
        设置配置值。

        Args:
            key: 配置键
            value: 配置值
        """
        self._data[key] = value

    @property
    def default_output_dir(self) -> str:
        """获取默认输出目录。"""
        return self.get("default_output_dir", "./output")

    @default_output_dir.setter
    def default_output_dir(self, value: str) -> None:
        self.set("default_output_dir", value)

    @property
    def favorite_templates(self) -> List[str]:
        """获取收藏的模板列表。"""
        return self.get("favorite_templates", [])

    @property
    def recent_projects(self) -> List[Dict[str, str]]:
        """获取最近项目列表。"""
        return self.get("recent_projects", [])

    @property
    def author_name(self) -> str:
        """获取作者名称。"""
        return self.get("author_name", "")

    @author_name.setter
    def author_name(self, value: str) -> None:
        self.set("author_name", value)

    @property
    def author_email(self) -> str:
        """获取作者邮箱。"""
        return self.get("author_email", "")

    @author_email.setter
    def author_email(self, value: str) -> None:
        self.set("author_email", value)

    def add_favorite(self, template_id: str) -> None:
        """添加收藏模板。"""
        favorites = self.favorite_templates
        if template_id not in favorites:
            favorites.append(template_id)
            self.set("favorite_templates", favorites)

    def remove_favorite(self, template_id: str) -> None:
        """移除收藏模板。"""
        favorites = self.favorite_templates
        if template_id in favorites:
            favorites.remove(template_id)
            self.set("favorite_templates", favorites)

    def add_recent_project(self, name: str, template_id: str, path: str) -> None:
        """
        添加最近项目记录。

        Args:
            name: 项目名称
            template_id: 使用的模板ID
            path: 项目路径
        """
        import os
        recent = self.recent_projects
        new_entry = {
            "name": name,
            "template": template_id,
            "path": os.path.abspath(path),
        }
        # 移除已有同名项目
        recent = [r for r in recent if r.get("name") != name]
        recent.insert(0, new_entry)
        max_count = self.get("max_recent_projects", 10)
        self.set("recent_projects", recent[:max_count])

    def to_dict(self) -> Dict[str, Any]:
        """返回配置字典的副本。"""
        return dict(self._data)

    def reset(self) -> None:
        """重置为默认配置。"""
        self._data = dict(self.DEFAULT_CONFIG)
