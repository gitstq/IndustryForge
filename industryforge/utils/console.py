"""
彩色控制台输出工具
Colored console output utilities using ANSI escape codes.
Provides styled output for CLI interactions without external dependencies.
"""

import sys
import os


class Console:
    """控制台输出工具类，提供彩色输出、进度指示、表格显示等功能。"""

    # ANSI 颜色代码
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    UNDERLINE = "\033[4m"

    # 前景色
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    GRAY = "\033[90m"

    # 背景色
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"

    def __init__(self) -> None:
        """初始化控制台工具，检测是否支持彩色输出。"""
        self._supports_color = self._check_color_support()
        self._progress_step = 0
        self._progress_total = 0

    @staticmethod
    def _check_color_support() -> bool:
        """检测终端是否支持彩色输出。"""
        if os.getenv("NO_COLOR"):
            return False
        if os.getenv("FORCE_COLOR"):
            return True
        if not hasattr(sys.stdout, "isatty"):
            return False
        if not sys.stdout.isatty():
            return False
        if sys.platform == "win32":
            return os.getenv("ANSICON") is not None or "256color" in os.getenv("TERM", "")
        return True

    def _colorize(self, text: str, *codes: str) -> str:
        """为文本添加ANSI颜色代码。"""
        if not self._supports_color:
            return text
        return "".join(codes) + text + self.RESET

    def _strip_ansi(self, text: str) -> str:
        """移除文本中的ANSI转义码。"""
        import re
        return re.sub(r"\033\[[0-9;]*m", "", text)

    def _visible_length(self, text: str) -> int:
        """计算文本的可见长度（排除ANSI转义码）。"""
        return len(self._strip_ansi(text))

    # ---- 基础输出方法 ----

    def print(self, text: str = "", **kwargs) -> None:
        """打印普通文本。"""
        print(text, **kwargs)

    def success(self, message: str) -> None:
        """打印成功消息（绿色）。"""
        icon = self._colorize("[OK]", self.GREEN, self.BOLD)
        print(f"  {icon} {message}")

    def error(self, message: str) -> None:
        """打印错误消息（红色）。"""
        icon = self._colorize("[ERROR]", self.RED, self.BOLD)
        print(f"  {icon} {message}", file=sys.stderr)

    def warning(self, message: str) -> None:
        """打印警告消息（黄色）。"""
        icon = self._colorize("[WARN]", self.YELLOW, self.BOLD)
        print(f"  {icon} {message}")

    def info(self, message: str) -> None:
        """打印信息消息（蓝色）。"""
        icon = self._colorize("[INFO]", self.BLUE, self.BOLD)
        print(f"  {icon} {message}")

    def title(self, message: str) -> None:
        """打印标题（青色加粗）。"""
        text = self._colorize(message, self.CYAN, self.BOLD)
        print(f"\n{text}")
        underline = self._colorize("=" * self._visible_length(message), self.CYAN)
        print(f"{underline}")

    def subtitle(self, message: str) -> None:
        """打印副标题。"""
        text = self._colorize(message, self.BOLD)
        print(f"\n  {text}")
        dash = self._colorize("-" * (self._visible_length(message) + 2), self.DIM)
        print(f"  {dash}")

    def highlight(self, message: str) -> None:
        """打印高亮文本。"""
        print(self._colorize(message, self.YELLOW, self.BOLD))

    def dim(self, message: str) -> None:
        """打印暗淡文本。"""
        print(self._colorize(message, self.DIM))

    def bold(self, message: str) -> None:
        """打印加粗文本。"""
        print(self._colorize(message, self.BOLD))

    def colored(self, message: str, color: str) -> str:
        """返回带颜色的文本字符串。"""
        color_map = {
            "red": self.RED,
            "green": self.GREEN,
            "yellow": self.YELLOW,
            "blue": self.BLUE,
            "magenta": self.MAGENTA,
            "cyan": self.CYAN,
            "white": self.WHITE,
            "gray": self.GRAY,
        }
        code = color_map.get(color.lower(), self.RESET)
        return self._colorize(message, code)

    # ---- Banner 和 ASCII Art ----

    def banner(self) -> None:
        """打印 IndustryForge 启动横幅。"""
        art = r"""
    ╔══════════════════════════════════════════════════════════╗
    ║                                                          ║
    ║   ██╗  ██╗██╗   ██╗███╗   ██╗████████╗ █████╗ ██╗  ██╗  ║
    ║   ██║ ██╔╝██║   ██║████╗  ██║╚══██╔══╝██╔══██╗██║ ██╔╝  ║
    ║   █████╔╝ ██║   ██║██╔██╗ ██║   ██║   ███████║█████╔╝   ║
    ║   ██╔═██╗ ██║   ██║██║╚██╗██║   ██║   ██╔══██║██╔═██╗   ║
    ║   ██║  ██╗╚██████╔╝██║ ╚████║   ██║   ██║  ██║██║  ██╗  ║
    ║   ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝  ║
    ║                                                          ║
    ║         Cross-Industry AI Solution Template Engine       ║
    ║                    Version 1.0.0                         ║
    ║                                                          ║
    ╚══════════════════════════════════════════════════════════╝
"""
        print(self._colorize(art, self.CYAN))

    def mini_banner(self) -> None:
        """打印精简版横幅。"""
        text = self._colorize("IndustryForge", self.CYAN, self.BOLD)
        desc = self._colorize("v1.0.0 - Cross-Industry AI Solution Template Engine", self.DIM)
        print(f"\n  {text}  {desc}\n")

    # ---- 进度指示器 ----

    def progress_start(self, total: int, message: str = "") -> None:
        """开始进度显示。"""
        self._progress_total = total
        self._progress_step = 0
        if message:
            print(f"\n  {message}")

    def progress_update(self, current: int, message: str = "") -> None:
        """更新进度显示。"""
        self._progress_step = current
        percent = int((current / self._progress_total) * 100) if self._progress_total > 0 else 0
        bar_width = 30
        filled = int(bar_width * current / self._progress_total) if self._progress_total > 0 else 0
        bar = self._colorize("█" * filled, self.GREEN) + self._colorize("░" * (bar_width - filled), self.DIM)
        line = f"\r  [{bar}] {percent:3d}%"
        if message:
            line += f"  {self._colorize(message, self.DIM)}"
        sys.stdout.write(line)
        sys.stdout.flush()
        if current >= self._progress_total:
            sys.stdout.write("\n")
            sys.stdout.flush()

    def progress_finish(self, message: str = "") -> None:
        """完成进度显示。"""
        self.progress_update(self._progress_total, message)

    def step(self, step_num: int, total: int, message: str) -> None:
        """显示步骤信息。"""
        step_text = self._colorize(f"[{step_num}/{total}]", self.YELLOW)
        print(f"  {step_text} {message}")

    # ---- 表格显示 ----

    def table(self, headers: list, rows: list, col_widths: list = None) -> None:
        """
        显示格式化表格。

        Args:
            headers: 表头列表
            rows: 数据行列表（每行为字符串列表）
            col_widths: 列宽列表（可选，自动计算）
        """
        if not rows:
            self.warning("没有数据可显示")
            return

        num_cols = len(headers)

        if col_widths is None:
            col_widths = []
            for i in range(num_cols):
                max_w = self._visible_length(str(headers[i]))
                for row in rows:
                    if i < len(row):
                        max_w = max(max_w, self._visible_length(str(row[i])))
                col_widths.append(min(max_w + 2, 60))

        # 表头
        header_line = "  "
        for i, h in enumerate(headers):
            w = col_widths[i] if i < len(col_widths) else 20
            header_line += self._colorize(str(h).ljust(w), self.CYAN, self.BOLD)
        print(header_line)

        # 分隔线
        sep = "  "
        for i in range(num_cols):
            w = col_widths[i] if i < len(col_widths) else 20
            sep += self._colorize("─" * w, self.DIM)
        print(sep)

        # 数据行
        for row in rows:
            line = "  "
            for i in range(num_cols):
                w = col_widths[i] if i < len(col_widths) else 20
                val = str(row[i]) if i < len(row) else ""
                line += val.ljust(w)
            print(line)

    # ---- 交互式输入 ----

    def prompt(self, message: str, default: str = "") -> str:
        """获取用户输入。"""
        if default:
            prompt_text = self._colorize(f"  {message}", self.YELLOW) + self._colorize(f" [{default}]", self.DIM) + ": "
        else:
            prompt_text = self._colorize(f"  {message}", self.YELLOW) + ": "
        value = input(prompt_text).strip()
        return value if value else default

    def prompt_choice(self, message: str, choices: list, default: int = 0) -> int:
        """
        让用户从选项中选择。

        Args:
            message: 提示信息
            choices: 选项列表
            default: 默认选项索引

        Returns:
            选择的索引
        """
        print(f"\n  {self._colorize(message, self.YELLOW)}")
        for i, choice in enumerate(choices):
            marker = self._colorize(">", self.GREEN) if i == default else " "
            print(f"    {marker} {self._colorize(str(i + 1), self.BOLD)}. {choice}")
        while True:
            try:
                value = input(f"\n  {self._colorize('请选择', self.YELLOW)} [{default + 1}]: ").strip()
                if not value:
                    return default
                idx = int(value) - 1
                if 0 <= idx < len(choices):
                    return idx
                self.error(f"请输入 1-{len(choices)} 之间的数字")
            except (ValueError, EOFError):
                return default

    def prompt_yes_no(self, message: str, default: bool = True) -> bool:
        """获取是/否确认。"""
        hint = "Y/n" if default else "y/N"
        prompt_text = self._colorize(f"  {message}", self.YELLOW) + self._colorize(f" [{hint}]", self.DIM) + ": "
        value = input(prompt_text).strip().lower()
        if not value:
            return default
        return value in ("y", "yes", "是")

    # ---- 分隔线 ----

    def separator(self, char: str = "─", width: int = 60) -> None:
        """打印分隔线。"""
        print(self._colorize(char * width, self.DIM))

    def newline(self, count: int = 1) -> None:
        """打印空行。"""
        print("\n" * (count - 1))

    # ---- 文件树 ----

    def file_tree(self, files: list, prefix: str = "") -> None:
        """
        以树形结构显示文件列表。

        Args:
            files: 文件路径列表
            prefix: 行前缀
        """
        tree = {}
        for f in sorted(files):
            parts = f.replace("\\", "/").split("/")
            current = tree
            for part in parts[:-1]:
                if part not in current:
                    current[part] = {}
                current = current[part]
            current[parts[-1]] = None

        self._print_tree(tree, prefix)

    def _print_tree(self, tree: dict, prefix: str, is_last: bool = True) -> None:
        """递归打印树形结构。"""
        items = list(tree.items())
        for i, (name, children) in enumerate(items):
            is_last_item = i == len(items) - 1
            connector = "└── " if is_last_item else "├── "
            if children is None:
                icon = self._colorize("📄", self.GREEN) if name.endswith(".py") else self._colorize("📄", self.WHITE)
                print(f"{prefix}{connector}{icon} {name}")
            else:
                icon = self._colorize("📁", self.BLUE)
                print(f"{prefix}{connector}{icon} {name}/")
                extension = "    " if is_last_item else "│   "
                self._print_tree(children, prefix + extension, is_last_item)


# 全局控制台实例
console = Console()
