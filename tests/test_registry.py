"""模板注册表测试。"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from industryforge.templates.registry import TemplateRegistry


def test_registry_count():
    """测试注册表模板数量。"""
    registry = TemplateRegistry()
    assert registry.count() == 12
    print("[PASS] test_registry_count")


def test_registry_all_ids():
    """测试所有模板ID正确。"""
    registry = TemplateRegistry()
    ids = set(registry.list_ids())
    expected = {
        "finance", "healthcare", "education", "legal", "ecommerce",
        "manufacturing", "realestate", "hr", "media", "logistics",
        "agriculture", "government",
    }
    assert ids == expected
    print("[PASS] test_registry_all_ids")


def test_registry_template_metadata():
    """测试模板元数据完整性。"""
    registry = TemplateRegistry()
    for template in registry.list_all():
        assert template.get_id(), f"{template.get_id()}: 缺少ID"
        assert template.get_name(), f"{template.get_id()}: 缺少名称"
        assert template.get_description(), f"{template.get_id()}: 缺少描述"
        assert template.get_icon(), f"{template.get_id()}: 缺少图标"
        assert template.get_category(), f"{template.get_id()}: 缺少分类"
        assert len(template.get_tags()) > 0, f"{template.get_id()}: 缺少标签"
        assert len(template.get_features()) > 0, f"{template.get_id()}: 缺少功能"
        assert len(template.get_use_cases()) >= 5, f"{template.get_id()}: 用例不足5个"
        assert len(template.get_project_structure()) > 0, f"{template.get_id()}: 缺少项目结构"
    print("[PASS] test_registry_template_metadata")


def test_registry_search():
    """测试搜索功能。"""
    registry = TemplateRegistry()
    results = registry.search("金融")
    assert len(results) >= 1
    results = registry.search("AI")
    assert len(results) >= 1
    results = registry.search("不存在的模板xyz")
    assert len(results) == 0
    print("[PASS] test_registry_search")


def test_registry_filter():
    """测试筛选功能。"""
    registry = TemplateRegistry()
    categories = registry.get_categories()
    assert len(categories) > 0
    for cat in categories:
        results = registry.filter_by_category(cat)
        assert len(results) > 0
    print("[PASS] test_registry_filter")


if __name__ == "__main__":
    test_registry_count()
    test_registry_all_ids()
    test_registry_template_metadata()
    test_registry_search()
    test_registry_filter()
    print("\n所有注册表测试通过!")
