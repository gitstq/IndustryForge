"""
模板基类
Base template class defining the interface for all industry templates.
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Tuple


class BaseTemplate(ABC):
    """行业模板基类，定义所有行业模板的通用接口。"""

    @abstractmethod
    def get_id(self) -> str:
        """获取模板唯一标识符。"""
        ...

    @abstractmethod
    def get_name(self) -> str:
        """获取模板显示名称。"""
        ...

    @abstractmethod
    def get_description(self) -> str:
        """获取模板描述。"""
        ...

    @abstractmethod
    def get_icon(self) -> str:
        """获取模板图标（emoji）。"""
        ...

    @abstractmethod
    def get_category(self) -> str:
        """获取模板分类。"""
        ...

    @abstractmethod
    def get_tags(self) -> List[str]:
        """获取模板标签列表。"""
        ...

    @abstractmethod
    def get_features(self) -> List[str]:
        """获取模板功能特性列表。"""
        ...

    @abstractmethod
    def get_use_cases(self) -> List[Dict[str, str]]:
        """
        获取AI用例列表。

        Returns:
            用例字典列表，每个包含 name, description, priority
        """
        ...

    def get_project_structure(self) -> List[Dict[str, str]]:
        """
        获取项目文件结构。

        Returns:
            文件字典列表，每个包含 path, description
        """
        return self._build_project_structure()

    @abstractmethod
    def _build_project_structure(self) -> List[Dict[str, str]]:
        """构建项目文件结构。"""
        ...

    def get_file_content(self, file_path: str, variables: Dict[str, str]) -> str:
        """
        获取指定文件的内容。

        Args:
            file_path: 文件路径
            variables: 变量替换字典

        Returns:
            文件内容字符串
        """
        generators = self._get_file_generators()
        generator = generators.get(file_path)
        if generator:
            return generator(variables)
        return ""

    @abstractmethod
    def _get_file_generators(self) -> Dict[str, callable]:
        """
        获取文件内容生成器字典。

        Returns:
            {文件路径: 生成函数} 字典
        """
        ...

    def get_config_defaults(self) -> Dict[str, str]:
        """获取默认配置。"""
        return {}

    def get_interactive_questions(self) -> List[Dict[str, str]]:
        """
        获取交互式向导问题列表。

        Returns:
            问题字典列表，每个包含 key, question, default
        """
        return []

    def to_dict(self) -> Dict[str, object]:
        """将模板信息转换为字典。"""
        return {
            "id": self.get_id(),
            "name": self.get_name(),
            "description": self.get_description(),
            "icon": self.get_icon(),
            "category": self.get_category(),
            "tags": self.get_tags(),
            "features": self.get_features(),
            "use_cases": self.get_use_cases(),
        }

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__}(id={self.get_id()}, name={self.get_name()})>"
