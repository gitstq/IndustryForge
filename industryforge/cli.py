"""
IndustryForge CLI 主入口
Main CLI entry point with argparse.
"""

import argparse
import sys
import os

from . import __version__
from .templates.registry import TemplateRegistry
from .core.engine import TemplateEngine
from .core.validator import ProjectValidator
from .utils.console import console


def create_parser() -> argparse.ArgumentParser:
    """创建命令行参数解析器。"""
    parser = argparse.ArgumentParser(
        prog="industryforge",
        description="IndustryForge - 轻量级跨行业AI解决方案模板引擎",
        epilog="使用 'industryforge <command> --help' 查看子命令帮助",
    )
    parser.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")

    subparsers = parser.add_subparsers(dest="command", help="可用命令")

    # list 命令
    list_parser = subparsers.add_parser("list", aliases=["ls"], help="列出所有可用行业模板")
    list_parser.add_argument("--category", "-c", help="按分类筛选")
    list_parser.add_argument("--tag", "-t", help="按标签筛选")
    list_parser.add_argument("--search", "-s", help="搜索关键词")
    list_parser.add_argument("--json", action="store_true", help="以JSON格式输出")

    # generate 命令
    gen_parser = subparsers.add_parser("generate", aliases=["gen"], help="从模板生成项目")
    gen_parser.add_argument("--industry", "-i", help="行业模板ID")
    gen_parser.add_argument("--name", "-n", help="项目名称")
    gen_parser.add_argument("--output", "-o", default="./output", help="输出目录 (默认: ./output)")
    gen_parser.add_argument("--description", "-d", help="项目描述")
    gen_parser.add_argument("--author", "-a", help="作者")
    gen_parser.add_argument("--version", "-v", default="1.0.0", help="项目版本 (默认: 1.0.0)")
    gen_parser.add_argument("--interactive", action="store_true", help="交互式模式")

    # validate 命令
    val_parser = subparsers.add_parser("validate", aliases=["val"], help="验证项目结构")
    val_parser.add_argument("project_dir", help="项目目录路径")

    # info 命令
    info_parser = subparsers.add_parser("info", help="查看模板详细信息")
    info_parser.add_argument("template_id", help="模板ID")

    # version 命令
    subparsers.add_parser("version", help="显示版本信息")

    return parser


def cmd_list(args) -> int:
    """执行 list 命令。"""
    registry = TemplateRegistry()

    templates = registry.list_all()
    if args.category:
        templates = registry.filter_by_category(args.category)
    if args.tag:
        templates = registry.filter_by_tag(args.tag)
    if args.search:
        templates = registry.search(args.search)

    if not templates:
        console.warning("未找到匹配的模板")
        return 1

    if args.json:
        import json
        data = [t.to_dict() for t in templates]
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0

    console.mini_banner()
    console.title(f"可用模板 ({len(templates)})")

    headers = ["ID", "名称", "分类", "图标", "描述"]
    rows = []
    for t in templates:
        rows.append([
            t.get_id(),
            t.get_name(),
            t.get_category(),
            t.get_icon(),
            t.get_description()[:40] + "..." if len(t.get_description()) > 40 else t.get_description(),
        ])
    console.table(headers, rows)
    console.newline()
    console.info(f"共 {len(templates)} 个模板 | 分类: {', '.join(registry.get_categories())}")
    return 0


def cmd_generate(args) -> int:
    """执行 generate 命令。"""
    registry = TemplateRegistry()
    engine = TemplateEngine()

    # 确定模板
    if not args.industry:
        # 交互式选择模板
        console.mini_banner()
        console.title("选择行业模板")
        templates = registry.list_all()
        choices = [f"{t.get_icon()} {t.get_name()} ({t.get_id()})" for t in templates]
        idx = console.prompt_choice("请选择行业模板", choices)
        template = templates[idx]
    else:
        template = registry.get(args.industry)
        if not template:
            console.error(f"未找到模板: {args.industry}")
            console.info(f"可用模板: {', '.join(registry.list_ids())}")
            return 1

    # 确定项目名称
    if not args.name:
        if args.interactive:
            project_name = console.prompt("项目名称", template.get_id() + "_project")
        else:
            project_name = template.get_id() + "_project"
    else:
        project_name = args.name

    # 生成
    result = engine.generate(
        template=template,
        project_name=project_name,
        output_dir=args.output,
        description=args.description or "",
        author=args.author or "",
        version=args.version,
    )

    if result["success"]:
        console.newline()
        console.success(f"项目 '{result['project_name']}' 生成成功!")
        console.info(f"模板: {template.get_icon()} {template.get_name()}")
        console.info(f"输出: {os.path.abspath(result['output_dir'])}")
        console.info(f"文件数: {result['generated_files']}/{result['total_files']}")

        # 显示文件树
        console.newline()
        console.subtitle("项目结构")
        console.file_tree(result["generated_file_list"])
        console.newline()
        console.info(f"进入项目目录: cd {result['output_dir']}")
        console.info("运行项目: python main.py")
        return 0
    else:
        console.error(f"项目生成失败: {result.get('error', '未知错误')}")
        if result.get("failed_file_list"):
            console.error(f"失败文件: {', '.join(result['failed_file_list'])}")
        return 1


def cmd_validate(args) -> int:
    """执行 validate 命令。"""
    validator = ProjectValidator()
    report = validator.validate(args.project_dir)
    validator.print_report(report)
    return 0 if report["valid"] else 1


def cmd_info(args) -> int:
    """执行 info 命令。"""
    registry = TemplateRegistry()
    template = registry.get(args.template_id)

    if not template:
        console.error(f"未找到模板: {args.template_id}")
        console.info(f"可用模板: {', '.join(registry.list_ids())}")
        return 1

    console.mini_banner()
    console.title(f"{template.get_icon()} {template.get_name()}")

    info = template.to_dict()
    console.info(f"ID:          {info['id']}")
    console.info(f"分类:        {info['category']}")
    console.info(f"描述:        {info['description']}")
    console.info(f"标签:        {', '.join(info['tags'])}")
    console.newline()

    console.subtitle("功能特性")
    for feature in info["features"]:
        console.print(f"  * {feature}")

    console.newline()
    console.subtitle("AI用例")
    headers = ["用例", "描述", "优先级"]
    rows = []
    for uc in info["use_cases"]:
        rows.append([
            uc["name"],
            uc["description"][:35] + "..." if len(uc["description"]) > 35 else uc["description"],
            uc["priority"],
        ])
    console.table(headers, rows)

    console.newline()
    console.subtitle("项目结构")
    structure = template.get_project_structure()
    for item in structure:
        console.print(f"  {item['path']:<40} # {item['description']}")

    console.newline()
    console.subtitle("交互配置")
    questions = template.get_interactive_questions()
    if questions:
        for q in questions:
            console.print(f"  {q['question']} (默认: {q['default']})")
    else:
        console.dim("  无额外配置项")

    return 0


def cmd_version(args) -> int:
    """执行 version 命令。"""
    console.mini_banner()
    console.info(f"IndustryForge 版本: {__version__}")
    console.info(f"Python 版本: {sys.version.split()[0]}")
    registry = TemplateRegistry()
    console.info(f"内置模板数: {registry.count()}")
    return 0


def main(argv: list = None) -> int:
    """
    CLI主入口函数。

    Args:
        argv: 命令行参数列表，默认使用sys.argv

    Returns:
        退出码
    """
    parser = create_parser()
    args = parser.parse_args(argv)

    if not args.command:
        console.banner()
        parser.print_help()
        return 0

    command_map = {
        "list": cmd_list,
        "ls": cmd_list,
        "generate": cmd_generate,
        "gen": cmd_generate,
        "validate": cmd_validate,
        "val": cmd_validate,
        "info": cmd_info,
        "version": cmd_version,
    }

    handler = command_map.get(args.command)
    if handler:
        try:
            return handler(args)
        except KeyboardInterrupt:
            console.newline()
            console.warning("操作已取消")
            return 130
        except Exception as e:
            console.error(f"发生错误: {e}")
            return 1
    else:
        console.error(f"未知命令: {args.command}")
        parser.print_help()
        return 1


if __name__ == "__main__":
    sys.exit(main())
