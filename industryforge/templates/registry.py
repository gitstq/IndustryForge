"""
模板注册表
Template registry - manages all built-in industry templates.
"""

from typing import Dict, List, Optional
from .base import BaseTemplate


class TemplateRegistry:
    """模板注册表，管理所有内置行业模板。"""

    def __init__(self) -> None:
        """初始化注册表，加载所有内置模板。"""
        self._templates: Dict[str, BaseTemplate] = {}
        self._load_builtin_templates()

    def _load_builtin_templates(self) -> None:
        """加载所有内置行业模板。"""
        from .industries.finance import FinanceTemplate
        from .industries.healthcare import HealthcareTemplate
        from .industries.education import EducationTemplate
        from .industries.legal import LegalTemplate
        from .industries.ecommerce import EcommerceTemplate
        from .industries.manufacturing import ManufacturingTemplate
        from .industries.realestate import RealestateTemplate
        from .industries.hr import HrTemplate
        from .industries.media import MediaTemplate
        from .industries.logistics import LogisticsTemplate
        from .industries.agriculture import AgricultureTemplate
        from .industries.government import GovernmentTemplate

        builtin_templates = [
            FinanceTemplate(),
            HealthcareTemplate(),
            EducationTemplate(),
            LegalTemplate(),
            EcommerceTemplate(),
            ManufacturingTemplate(),
            RealestateTemplate(),
            HrTemplate(),
            MediaTemplate(),
            LogisticsTemplate(),
            AgricultureTemplate(),
            GovernmentTemplate(),
        ]

        for template in builtin_templates:
            self._templates[template.get_id()] = template

    def register(self, template: BaseTemplate) -> None:
        """
        注册新模板。

        Args:
            template: 模板实例
        """
        self._templates[template.get_id()] = template

    def unregister(self, template_id: str) -> bool:
        """
        注销模板。

        Args:
            template_id: 模板ID

        Returns:
            是否成功注销
        """
        if template_id in self._templates:
            del self._templates[template_id]
            return True
        return False

    def get(self, template_id: str) -> Optional[BaseTemplate]:
        """
        获取指定模板。

        Args:
            template_id: 模板ID

        Returns:
            模板实例，不存在返回None
        """
        return self._templates.get(template_id)

    def list_all(self) -> List[BaseTemplate]:
        """获取所有已注册模板列表。"""
        return list(self._templates.values())

    def list_ids(self) -> List[str]:
        """获取所有模板ID列表。"""
        return list(self._templates.keys())

    def search(self, keyword: str) -> List[BaseTemplate]:
        """
        搜索模板。

        Args:
            keyword: 搜索关键词

        Returns:
            匹配的模板列表
        """
        keyword_lower = keyword.lower()
        results = []
        for template in self._templates.values():
            searchable = " ".join([
                template.get_id(),
                template.get_name(),
                template.get_description(),
                template.get_category(),
                " ".join(template.get_tags()),
                " ".join(template.get_features()),
            ]).lower()
            if keyword_lower in searchable:
                results.append(template)
        return results

    def filter_by_category(self, category: str) -> List[BaseTemplate]:
        """
        按分类筛选模板。

        Args:
            category: 分类名称

        Returns:
            匹配的模板列表
        """
        return [
            t for t in self._templates.values()
            if t.get_category() == category
        ]

    def filter_by_tag(self, tag: str) -> List[BaseTemplate]:
        """
        按标签筛选模板。

        Args:
            tag: 标签名称

        Returns:
            匹配的模板列表
        """
        return [
            t for t in self._templates.values()
            if tag in t.get_tags()
        ]

    def get_categories(self) -> List[str]:
        """获取所有分类列表。"""
        categories = set(t.get_category() for t in self._templates.values())
        return sorted(categories)

    def get_all_tags(self) -> List[str]:
        """获取所有标签列表。"""
        tags = set()
        for t in self._templates.values():
            tags.update(t.get_tags())
        return sorted(tags)

    def count(self) -> int:
        """获取已注册模板数量。"""
        return len(self._templates)

    def exists(self, template_id: str) -> bool:
        """检查模板是否存在。"""
        return template_id in self._templates

    def get_summary(self) -> Dict:
        """获取注册表摘要信息。"""
        return {
            "total_templates": self.count(),
            "categories": self.get_categories(),
            "tags": self.get_all_tags(),
            "template_ids": self.list_ids(),
        }
