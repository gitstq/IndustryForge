"""模板引擎测试。"""
import sys
import os
import shutil
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from industryforge.core.engine import TemplateEngine
from industryforge.templates.registry import TemplateRegistry


def test_registry_loads_all_templates():
    """测试模板注册表加载所有12个模板。"""
    registry = TemplateRegistry()
    assert registry.count() == 12, f"期望12个模板，实际{registry.count()}个"
    print("[PASS] test_registry_loads_all_templates")


def test_registry_get_template():
    """测试获取指定模板。"""
    registry = TemplateRegistry()
    template = registry.get("finance")
    assert template is not None
    assert template.get_name() == "金融服务"
    print("[PASS] test_registry_get_template")


def test_registry_search():
    """测试搜索模板。"""
    registry = TemplateRegistry()
    results = registry.search("金融")
    assert len(results) >= 1
    print("[PASS] test_registry_search")


def test_registry_categories():
    """测试获取分类列表。"""
    registry = TemplateRegistry()
    categories = registry.get_categories()
    assert len(categories) > 0
    print("[PASS] test_registry_categories")


def test_registry_all_ids():
    """测试所有模板ID。"""
    registry = TemplateRegistry()
    ids = registry.list_ids()
    expected = {"finance", "healthcare", "education", "legal", "ecommerce",
                "manufacturing", "realestate", "hr", "media", "logistics",
                "agriculture", "government"}
    assert set(ids) == expected, f"模板ID不匹配: 缺少 {expected - set(ids)}, 多余 {set(ids) - expected}"
    print("[PASS] test_registry_all_ids")


def test_engine_generates_project():
    """测试引擎生成项目结构。"""
    registry = TemplateRegistry()
    template = registry.get("finance")
    engine = TemplateEngine()

    with tempfile.TemporaryDirectory() as tmpdir:
        result = engine.generate(
            template=template,
            project_name="test_finance_project",
            output_dir=tmpdir,
            description="测试项目",
            author="Test Author",
            version="0.1.0",
        )

        assert result["success"], f"生成失败: {result}"
        assert result["generated_files"] > 0
        assert os.path.exists(os.path.join(tmpdir, "test_finance_project", "README.md"))
        assert os.path.exists(os.path.join(tmpdir, "test_finance_project", "main.py"))
        assert os.path.exists(os.path.join(tmpdir, "test_finance_project", "config.yaml"))
        print(f"[PASS] test_engine_generates_project (生成 {result['generated_files']} 个文件)")


def test_engine_generates_all_templates():
    """测试引擎能生成所有12个模板。"""
    registry = TemplateRegistry()
    engine = TemplateEngine()

    with tempfile.TemporaryDirectory() as tmpdir:
        for template_id in registry.list_ids():
            template = registry.get(template_id)
            result = engine.generate(
                template=template,
                project_name=f"test_{template_id}",
                output_dir=tmpdir,
            )
            assert result["success"], f"模板 {template_id} 生成失败: {result}"

    print(f"[PASS] test_engine_generates_all_templates (全部 {registry.count()} 个模板)")


def test_engine_variable_substitution():
    """测试变量替换。"""
    registry = TemplateRegistry()
    template = registry.get("education")
    engine = TemplateEngine()

    with tempfile.TemporaryDirectory() as tmpdir:
        result = engine.generate(
            template=template,
            project_name="my_education_project",
            output_dir=tmpdir,
            description="My Education AI",
            author="John Doe",
            version="2.0.0",
        )

        # 检查README中的变量替换
        readme_path = os.path.join(tmpdir, "my_education_project", "README.md")
        if os.path.exists(readme_path):
            with open(readme_path, "r", encoding="utf-8") as f:
                content = f.read()
            assert "my_education_project" in content
            assert "My Education AI" in content
            assert "John Doe" in content
            print("[PASS] test_engine_variable_substitution")


if __name__ == "__main__":
    test_registry_loads_all_templates()
    test_registry_get_template()
    test_registry_search()
    test_registry_categories()
    test_registry_all_ids()
    test_engine_generates_project()
    test_engine_generates_all_templates()
    test_engine_variable_substitution()
    print("\n所有引擎测试通过!")
