"""
项目验证器
Project structure validation engine.
"""

import os
import ast
import re
from typing import Dict, List, Optional, Tuple

from ..utils.console import console
from ..utils.fs import FileSystem


class ProjectValidator:
    """项目结构验证器，检查生成项目的完整性和正确性。"""

    REQUIRED_FILES = ["README.md", "main.py", "config.yaml", "requirements.txt"]
    RECOMMENDED_FILES = [".env.example", "docker-compose.yml", "tests/"]

    def __init__(self) -> None:
        """初始化验证器。"""
        self._fs = FileSystem()

    def validate(self, project_dir: str) -> Dict:
        """
        验证项目结构。

        Args:
            project_dir: 项目目录路径

        Returns:
            验证报告字典
        """
        if not self._fs.directory_exists(project_dir):
            return {
                "valid": False,
                "project_dir": project_dir,
                "error": "项目目录不存在",
                "checks": [],
                "summary": {"total": 0, "passed": 0, "failed": 0, "warnings": 0},
            }

        checks = []
        checks.append(self._check_required_files(project_dir))
        checks.append(self._check_recommended_files(project_dir))
        checks.append(self._check_python_syntax(project_dir))
        checks.append(self._check_config_yaml(project_dir))
        checks.append(self._check_requirements_txt(project_dir))
        checks.append(self._check_source_structure(project_dir))

        passed = sum(1 for c in checks if c["status"] == "pass")
        failed = sum(1 for c in checks if c["status"] == "fail")
        warnings = sum(1 for c in checks if c["status"] == "warn")

        return {
            "valid": failed == 0,
            "project_dir": project_dir,
            "checks": checks,
            "summary": {
                "total": len(checks),
                "passed": passed,
                "failed": failed,
                "warnings": warnings,
            },
        }

    def _check_required_files(self, project_dir: str) -> Dict:
        """检查必需文件是否存在。"""
        missing = []
        for f in self.REQUIRED_FILES:
            path = os.path.join(project_dir, f)
            if not self._fs.file_exists(path) and not self._fs.directory_exists(path):
                missing.append(f)

        if not missing:
            return {"name": "必需文件检查", "status": "pass", "message": "所有必需文件存在"}
        else:
            return {
                "name": "必需文件检查",
                "status": "fail",
                "message": f"缺少必需文件: {', '.join(missing)}",
                "missing": missing,
            }

    def _check_recommended_files(self, project_dir: str) -> Dict:
        """检查推荐文件是否存在。"""
        missing = []
        for f in self.RECOMMENDED_FILES:
            path = os.path.join(project_dir, f)
            if not self._fs.file_exists(path) and not self._fs.directory_exists(path):
                missing.append(f)

        if not missing:
            return {"name": "推荐文件检查", "status": "pass", "message": "所有推荐文件存在"}
        else:
            return {
                "name": "推荐文件检查",
                "status": "warn",
                "message": f"缺少推荐文件: {', '.join(missing)}",
                "missing": missing,
            }

    def _check_python_syntax(self, project_dir: str) -> Dict:
        """检查所有Python文件的语法。"""
        py_files = self._fs.find_files(project_dir, "*.py")
        errors = []

        for py_file in py_files:
            full_path = os.path.join(project_dir, py_file)
            try:
                with open(full_path, "r", encoding="utf-8") as f:
                    source = f.read()
                ast.parse(source)
            except SyntaxError as e:
                errors.append({"file": py_file, "line": e.lineno, "message": str(e)})
            except Exception as e:
                errors.append({"file": py_file, "line": None, "message": str(e)})

        if not errors:
            return {
                "name": "Python语法检查",
                "status": "pass",
                "message": f"所有 {len(py_files)} 个Python文件语法正确",
            }
        else:
            return {
                "name": "Python语法检查",
                "status": "fail",
                "message": f"{len(errors)} 个文件存在语法错误",
                "errors": errors,
            }

    def _check_config_yaml(self, project_dir: str) -> Dict:
        """检查config.yaml结构。"""
        config_path = os.path.join(project_dir, "config.yaml")
        if not self._fs.file_exists(config_path):
            return {"name": "配置文件检查", "status": "fail", "message": "config.yaml 不存在"}

        content = self._fs.read_file(config_path)
        if content is None:
            return {"name": "配置文件检查", "status": "fail", "message": "无法读取config.yaml"}

        # 简单检查YAML结构
        lines = [l.strip() for l in content.split("\n") if l.strip() and not l.strip().startswith("#")]
        has_project = any("project:" in l or "name:" in l for l in lines)
        has_api = any("api:" in l or "port:" in l for l in lines)

        if has_project:
            return {"name": "配置文件检查", "status": "pass", "message": "config.yaml 结构正常"}
        else:
            return {"name": "配置文件检查", "status": "warn", "message": "config.yaml 可能缺少必要配置项"}

    def _check_requirements_txt(self, project_dir: str) -> Dict:
        """检查requirements.txt。"""
        req_path = os.path.join(project_dir, "requirements.txt")
        if not self._fs.file_exists(req_path):
            return {"name": "依赖文件检查", "status": "fail", "message": "requirements.txt 不存在"}

        content = self._fs.read_file(req_path)
        if content is None:
            return {"name": "依赖文件检查", "status": "fail", "message": "无法读取requirements.txt"}

        lines = [l.strip() for l in content.split("\n") if l.strip() and not l.startswith("#")]
        # 验证每行格式
        invalid = []
        for line in lines:
            # 简单检查：应该包含字母和可能的版本号
            if not re.match(r"^[a-zA-Z]", line):
                invalid.append(line)

        if not invalid:
            return {
                "name": "依赖文件检查",
                "status": "pass",
                "message": f"requirements.txt 包含 {len(lines)} 个依赖",
            }
        else:
            return {
                "name": "依赖文件检查",
                "status": "warn",
                "message": f"可能存在无效依赖: {', '.join(invalid[:3])}",
            }

    def _check_source_structure(self, project_dir: str) -> Dict:
        """检查源码目录结构。"""
        src_dir = os.path.join(project_dir, "src")
        if not self._fs.directory_exists(src_dir):
            return {"name": "源码结构检查", "status": "warn", "message": "src/ 目录不存在"}

        py_files = self._fs.find_files(src_dir, "*.py")
        has_init = any(f == "__init__.py" for f in py_files)

        if has_init and len(py_files) >= 2:
            return {
                "name": "源码结构检查",
                "status": "pass",
                "message": f"src/ 目录包含 {len(py_files)} 个Python文件",
            }
        else:
            return {
                "name": "源码结构检查",
                "status": "warn",
                "message": "src/ 目录文件较少或缺少__init__.py",
            }

    def print_report(self, report: Dict) -> None:
        """打印验证报告。"""
        console.newline()
        console.title("项目验证报告")

        summary = report["summary"]
        console.info(f"项目目录: {report['project_dir']}")
        console.info(f"总检查项: {summary['total']}")

        if summary["passed"] > 0:
            console.success(f"通过: {summary['passed']}")
        if summary["warnings"] > 0:
            console.warning(f"警告: {summary['warnings']}")
        if summary["failed"] > 0:
            console.error(f"失败: {summary['failed']}")

        console.newline()
        for check in report["checks"]:
            if check["status"] == "pass":
                console.success(f"  {check['name']}: {check['message']}")
            elif check["status"] == "warn":
                console.warning(f"  {check['name']}: {check['message']}")
            else:
                console.error(f"  {check['name']}: {check['message']}")

        console.newline()
        if report["valid"]:
            console.success("项目验证通过!")
        else:
            console.error("项目验证未通过，请检查上述问题。")
