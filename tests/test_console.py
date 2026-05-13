"""控制台输出测试。"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from industryforge.utils.console import Console


def test_console_init():
    """测试控制台初始化。"""
    c = Console()
    assert c is not None
    print("[PASS] test_console_init")


def test_colored_output():
    """测试彩色输出。"""
    c = Console()
    result = c.colored("test", "red")
    assert isinstance(result, str)
    assert "test" in result
    print("[PASS] test_colored_output")


def test_strip_ansi():
    """测试ANSI转义码移除。"""
    c = Console()
    text = c._colorize("hello", c.RED)
    stripped = c._strip_ansi(text)
    assert stripped == "hello"
    print("[PASS] test_strip_ansi")


def test_visible_length():
    """测试可见长度计算。"""
    c = Console()
    text = c._colorize("hello", c.RED, c.BOLD)
    assert c._visible_length(text) == 5
    print("[PASS] test_visible_length")


def test_table():
    """测试表格显示。"""
    c = Console()
    headers = ["名称", "值"]
    rows = [["a", "1"], ["b", "2"]]
    # 不应抛出异常
    c.table(headers, rows)
    print("[PASS] test_table")


def test_file_tree():
    """测试文件树显示。"""
    c = Console()
    files = ["README.md", "main.py", "src/__init__.py", "src/models/test.py"]
    c.file_tree(files)
    print("[PASS] test_file_tree")


def test_banner():
    """测试横幅显示。"""
    c = Console()
    c.mini_banner()
    print("[PASS] test_banner")


if __name__ == "__main__":
    test_console_init()
    test_colored_output()
    test_strip_ansi()
    test_visible_length()
    test_table()
    test_file_tree()
    test_banner()
    print("\n所有控制台测试通过!")
