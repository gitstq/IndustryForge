"""
模板引擎
Main template engine - generates project structures from templates.
"""

import os
import sys
from datetime import datetime
from typing import Dict, List, Optional

from .renderer import Renderer
from ..templates.base import BaseTemplate
from ..utils.console import console
from ..utils.fs import FileSystem


class TemplateEngine:
    """模板引擎，负责从模板生成完整的项目目录结构。"""

    def __init__(self) -> None:
        """初始化模板引擎。"""
        self._renderer = Renderer()
        self._fs = FileSystem()

    def generate(
        self,
        template: BaseTemplate,
        project_name: str,
        output_dir: str,
        description: str = "",
        author: str = "",
        version: str = "1.0.0",
        extra_variables: Optional[Dict[str, str]] = None,
        extra_conditions: Optional[Dict[str, bool]] = None,
    ) -> Dict:
        """
        从模板生成项目。

        Args:
            template: 行业模板实例
            project_name: 项目名称
            output_dir: 输出目录
            description: 项目描述
            author: 作者
            version: 版本号
            extra_variables: 额外变量
            extra_conditions: 额外条件

        Returns:
            生成结果字典
        """
        # 构建变量字典
        variables = {
            "project_name": project_name,
            "industry": template.get_name(),
            "description": description or template.get_description(),
            "author": author or "IndustryForge User",
            "date": datetime.now().strftime("%Y-%m-%d"),
            "version": version,
            "year": str(datetime.now().year),
        }
        if extra_variables:
            variables.update(extra_variables)

        # 构建条件字典
        conditions = {
            "include_docker": True,
            "include_tests": True,
            "include_docs": True,
        }
        if extra_conditions:
            conditions.update(extra_conditions)

        # 获取项目结构
        project_structure = template.get_project_structure()
        file_generators = template._get_file_generators()

        # 确保输出目录存在
        project_path = os.path.join(output_dir, project_name)
        if not self._fs.ensure_directory(project_path):
            return {"success": False, "error": f"无法创建目录: {project_path}"}

        # 生成文件
        generated_files = []
        failed_files = []
        total_files = len(project_structure)

        console.progress_start(total_files, f"正在生成 {template.get_name()} 项目...")

        for i, file_info in enumerate(project_structure):
            file_path = file_info["path"]
            full_path = os.path.join(project_path, file_path)

            # 渲染路径中的变量
            rendered_path = Renderer.render_path(file_path, variables)
            rendered_full_path = os.path.join(project_path, rendered_path)

            try:
                # 获取文件内容
                generator = file_generators.get(file_path)
                if generator:
                    content = generator(variables)
                    # 渲染内容中的变量
                    self._renderer.set_variables(variables)
                    self._renderer.set_conditions(conditions)
                    content = self._renderer.render(content)
                else:
                    content = ""

                # 写入文件
                if self._fs.write_file(rendered_full_path, content):
                    generated_files.append(rendered_path)
                else:
                    failed_files.append(rendered_path)

            except Exception as e:
                failed_files.append(rendered_path)
                console.warning(f"生成文件失败 {rendered_path}: {e}")

            console.progress_update(i + 1, rendered_path)

        console.progress_finish()

        result = {
            "success": len(failed_files) == 0,
            "project_name": project_name,
            "template_id": template.get_id(),
            "template_name": template.get_name(),
            "output_dir": project_path,
            "total_files": total_files,
            "generated_files": len(generated_files),
            "failed_files": len(failed_files),
            "generated_file_list": generated_files,
            "failed_file_list": failed_files,
        }

        return result

    def generate_interactive(
        self,
        template: BaseTemplate,
        output_dir: str = "./output",
    ) -> Optional[Dict]:
        """
        交互式生成项目。

        Args:
            template: 行业模板实例
            output_dir: 输出目录

        Returns:
            生成结果字典，取消返回None
        """
        console.mini_banner()
        console.title(f"创建 {template.get_name()} 项目")

        # 收集基本信息
        project_name = console.prompt("项目名称", template.get_id() + "_project")
        description = console.prompt("项目描述", template.get_description())
        author = console.prompt("作者", "")
        version = console.prompt("版本号", "1.0.0")

        # 收集模板特定问题
        extra_variables = {}
        questions = template.get_interactive_questions()
        if questions:
            console.subtitle("行业配置")
            for q in questions:
                answer = console.prompt(q["question"], q["default"])
                extra_variables[q["key"]] = answer

        # 确认
        console.newline()
        console.info(f"模板: {template.get_icon()} {template.get_name()}")
        console.info(f"项目: {project_name}")
        console.info(f"输出: {os.path.abspath(os.path.join(output_dir, project_name))}")
        console.newline()

        if not console.prompt_yes_no("确认生成？"):
            console.warning("已取消")
            return None

        return self.generate(
            template=template,
            project_name=project_name,
            output_dir=output_dir,
            description=description,
            author=author,
            version=version,
            extra_variables=extra_variables,
        )
