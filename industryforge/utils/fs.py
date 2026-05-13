"""
文件系统工具模块
File system utilities for project generation and management.
"""

import os
import sys
import stat
import shutil
from pathlib import Path
from typing import List, Optional, Dict


class FileSystem:
    """文件系统操作工具类，提供安全的文件和目录操作。"""

    @staticmethod
    def ensure_directory(path: str) -> bool:
        """
        确保目录存在，不存在则创建。

        Args:
            path: 目录路径

        Returns:
            是否成功
        """
        try:
            Path(path).mkdir(parents=True, exist_ok=True)
            return True
        except (OSError, PermissionError) as e:
            print(f"创建目录失败: {path} - {e}", file=sys.stderr)
            return False

    @staticmethod
    def write_file(path: str, content: str, encoding: str = "utf-8") -> bool:
        """
        安全写入文件内容。

        Args:
            path: 文件路径
            content: 文件内容
            encoding: 文件编码

        Returns:
            是否成功
        """
        try:
            file_path = Path(path)
            FileSystem.ensure_directory(str(file_path.parent))
            file_path.write_text(content, encoding=encoding)
            return True
        except (OSError, PermissionError) as e:
            print(f"写入文件失败: {path} - {e}", file=sys.stderr)
            return False

    @staticmethod
    def read_file(path: str, encoding: str = "utf-8") -> Optional[str]:
        """
        读取文件内容。

        Args:
            path: 文件路径
            encoding: 文件编码

        Returns:
            文件内容，失败返回 None
        """
        try:
            return Path(path).read_text(encoding=encoding)
        except (OSError, FileNotFoundError, PermissionError) as e:
            print(f"读取文件失败: {path} - {e}", file=sys.stderr)
            return None

    @staticmethod
    def file_exists(path: str) -> bool:
        """检查文件是否存在。"""
        return Path(path).is_file()

    @staticmethod
    def directory_exists(path: str) -> bool:
        """检查目录是否存在。"""
        return Path(path).is_dir()

    @staticmethod
    def list_files(directory: str, recursive: bool = False) -> List[str]:
        """
        列出目录中的文件。

        Args:
            directory: 目录路径
            recursive: 是否递归列出

        Returns:
            文件路径列表（相对路径）
        """
        base = Path(directory)
        if not base.is_dir():
            return []
        if recursive:
            return [
                str(f.relative_to(base))
                for f in base.rglob("*")
                if f.is_file()
            ]
        else:
            return [
                str(f.relative_to(base))
                for f in base.iterdir()
                if f.is_file()
            ]

    @staticmethod
    def list_directories(directory: str) -> List[str]:
        """列出目录中的子目录。"""
        base = Path(directory)
        if not base.is_dir():
            return []
        return [str(f.relative_to(base)) for f in base.iterdir() if f.is_dir()]

    @staticmethod
    def delete_directory(path: str) -> bool:
        """安全删除目录。"""
        try:
            if Path(path).exists():
                shutil.rmtree(path)
            return True
        except (OSError, PermissionError) as e:
            print(f"删除目录失败: {path} - {e}", file=sys.stderr)
            return False

    @staticmethod
    def copy_directory(src: str, dst: str) -> bool:
        """复制目录。"""
        try:
            if Path(src).is_dir():
                shutil.copytree(src, dst, dirs_exist_ok=True)
            return True
        except (OSError, PermissionError) as e:
            print(f"复制目录失败: {src} -> {dst} - {e}", file=sys.stderr)
            return False

    @staticmethod
    def get_file_size(path: str) -> int:
        """获取文件大小（字节）。"""
        try:
            return Path(path).stat().st_size
        except OSError:
            return 0

    @staticmethod
    def make_executable(path: str) -> bool:
        """设置文件可执行权限。"""
        try:
            st = os.stat(path)
            os.chmod(path, st.st_mode | stat.S_IEXEC | stat.S_IXGRP | stat.S_IXOTH)
            return True
        except OSError:
            return False

    @staticmethod
    def find_files(directory: str, pattern: str) -> List[str]:
        """
        在目录中查找匹配模式的文件。

        Args:
            directory: 搜索目录
            pattern: glob 模式（如 *.py）

        Returns:
            匹配的文件路径列表
        """
        base = Path(directory)
        if not base.is_dir():
            return []
        return [str(f.relative_to(base)) for f in base.rglob(pattern) if f.is_file()]

    @staticmethod
    def get_project_files(project_dir: str) -> Dict[str, List[str]]:
        """
        获取项目目录的文件结构。

        Args:
            project_dir: 项目目录路径

        Returns:
            包含 files 和 directories 的字典
        """
        base = Path(project_dir)
        if not base.is_dir():
            return {"files": [], "directories": []}
        files = []
        directories = []
        for item in sorted(base.rglob("*")):
            rel = str(item.relative_to(base))
            if item.is_file():
                files.append(rel)
            elif item.is_dir():
                directories.append(rel)
        return {"files": files, "directories": directories}

    @staticmethod
    def is_empty_directory(path: str) -> bool:
        """检查目录是否为空。"""
        try:
            return not any(Path(path).iterdir())
        except OSError:
            return True

    @staticmethod
    def safe_filename(name: str) -> str:
        """
        将名称转换为安全的文件名。

        Args:
            name: 原始名称

        Returns:
            安全的文件名
        """
        safe_chars = "-_."
        result = []
        for char in name:
            if char.isalnum() or char in safe_chars:
                result.append(char)
            elif char in (" ", "/"):
                result.append("_")
            else:
                result.append("_")
        return "".join(result).strip("_")

    @staticmethod
    def count_lines(path: str) -> int:
        """统计文件行数。"""
        try:
            return sum(1 for _ in open(path, encoding="utf-8", errors="ignore"))
        except OSError:
            return 0
