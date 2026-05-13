"""项目验证器测试。"""
import sys
import os
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from industryforge.core.validator import ProjectValidator
from industryforge.core.engine import TemplateEngine
from industryforge.templates.registry import TemplateRegistry


def test_validator_missing_files():
    """测试验证器检测缺失文件。"""
    validator = ProjectValidator()
    with tempfile.TemporaryDirectory() as tmpdir:
        report = validator.validate(tmpdir)
        assert not report["valid"]
        assert any(c["status"] == "fail" for c in report["checks"])
        print("[PASS] test_validator_missing_files")


def test_validator_valid_project():
    """测试验证器通过有效项目。"""
    registry = TemplateRegistry()
    engine = TemplateEngine()
    validator = ProjectValidator()

    with tempfile.TemporaryDirectory() as tmpdir:
        template = registry.get("finance")
        result = engine.generate(
            template=template,
            project_name="valid_project",
            output_dir=tmpdir,
        )
        assert result["success"]

        project_dir = os.path.join(tmpdir, "valid_project")
        report = validator.validate(project_dir)
        assert report["valid"], f"验证失败: {report}"
        print("[PASS] test_validator_valid_project")


def test_validator_python_syntax():
    """测试Python语法检查。"""
    validator = ProjectValidator()
    with tempfile.TemporaryDirectory() as tmpdir:
        # 创建有语法错误的文件
        bad_file = os.path.join(tmpdir, "bad.py")
        with open(bad_file, "w") as f:
            f.write("def foo(\n")  # 语法错误

        report = validator.validate(tmpdir)
        syntax_check = next((c for c in report["checks"] if "语法" in c["name"]), None)
        assert syntax_check is not None
        assert syntax_check["status"] == "fail"
        print("[PASS] test_validator_python_syntax")


def test_validator_missing_directory():
    """测试验证不存在的目录。"""
    validator = ProjectValidator()
    report = validator.validate("/nonexistent/path")
    assert not report["valid"]
    assert report["error"] == "项目目录不存在"
    print("[PASS] test_validator_missing_directory")


if __name__ == "__main__":
    test_validator_missing_files()
    test_validator_valid_project()
    test_validator_python_syntax()
    test_validator_missing_directory()
    print("\n所有验证器测试通过!")
