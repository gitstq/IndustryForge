"""
文件/内容渲染器
File/content rendering with variable substitution.
"""

import re
import os
from typing import Dict, Optional


class Renderer:
    """文件内容渲染器，支持变量替换和条件生成。"""

    VARIABLE_PATTERN = re.compile(r"\{\{(\w+)\}\}")
    CONDITIONAL_PATTERN = re.compile(r"\{\{#if\s+(\w+)\}\}(.*?)\{\{/if\}\}", re.DOTALL)

    def __init__(self) -> None:
        """初始化渲染器。"""
        self._variables: Dict[str, str] = {}
        self._conditions: Dict[str, bool] = {}

    def set_variable(self, key: str, value: str) -> None:
        """设置模板变量。"""
        self._variables[key] = str(value)

    def set_variables(self, variables: Dict[str, str]) -> None:
        """批量设置模板变量。"""
        self._variables.update(variables)

    def set_condition(self, key: str, value: bool) -> None:
        """设置条件变量。"""
        self._conditions[key] = value

    def set_conditions(self, conditions: Dict[str, bool]) -> None:
        """批量设置条件变量。"""
        self._conditions.update(conditions)

    def render(self, content: str) -> str:
        """
        渲染模板内容，执行变量替换和条件处理。

        Args:
            content: 模板内容字符串

        Returns:
            渲染后的内容
        """
        # 先处理条件块
        result = self._process_conditionals(content)
        # 再处理变量替换
        result = self._process_variables(result)
        return result

    def render_file_content(self, content: str, variables: Dict[str, str]) -> str:
        """
        使用指定变量渲染文件内容。

        Args:
            content: 文件内容
            variables: 变量字典

        Returns:
            渲染后的内容
        """
        self._variables = dict(variables)
        return self.render(content)

    def _process_variables(self, content: str) -> str:
        """处理变量替换。"""
        def replace_var(match):
            var_name = match.group(1)
            value = self._variables.get(var_name, match.group(0))
            return value

        return self.VARIABLE_PATTERN.sub(replace_var, content)

    def _process_conditionals(self, content: str) -> str:
        """处理条件块。"""

        def replace_conditional(match):
            condition_key = match.group(1)
            block_content = match.group(2)
            if self._conditions.get(condition_key, False):
                return block_content
            return ""

        return self.CONDITIONAL_PATTERN.sub(replace_conditional, content)

    def get_missing_variables(self, content: str) -> list:
        """
        检查内容中未定义的变量。

        Args:
            content: 模板内容

        Returns:
            未定义的变量名列表
        """
        all_vars = set(self.VARIABLE_PATTERN.findall(content))
        defined = set(self._variables.keys())
        return sorted(all_vars - defined)

    @staticmethod
    def render_path(path: str, variables: Dict[str, str]) -> str:
        """
        渲染文件路径中的变量。

        Args:
            path: 文件路径
            variables: 变量字典

        Returns:
            渲染后的路径
        """
        result = path
        for key, value in variables.items():
            result = result.replace("{{" + key + "}}", value)
        return result
