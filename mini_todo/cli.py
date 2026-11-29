"""命令行入口。"""

from __future__ import annotations

import argparse
from pathlib import Path

from .storage import JsonStore

DEFAULT_DB = Path(".todo.json")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="mini-todo", description="命令行待办清单")
    parser.add_argument("--db", default=str(DEFAULT_DB), help="数据文件路径（默认 .todo.json）")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="新增任务")
    add.add_argument("title", help="任务内容")
    add.add_argument("-p", "--priority", type=int, default=0, help="优先级，数字越大越靠前（默认 0）")

    ls = sub.add_parser("list", help="列出任务")
    ls.add_argument("--all", action="store_true", help="包含已完成的任务")

    done = sub.add_parser("done", help="把任务标记为完成")
    done.add_argument("id", type=int)

    rm = sub.add_parser("rm", help="删除任务")
    rm.add_argument("id", type=int)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    store = JsonStore(args.db)

    if args.command == "add":
        task = store.add(args.title, priority=args.priority)
        print(f"已添加 #{task.id}: {task.title}（优先级 {task.priority}）")
    elif args.command == "list":
        tasks = sorted(store.list(show_done=args.all), key=lambda t: (-t.priority, t.id))
        if not tasks:
            print("暂无任务")
        for task in tasks:
            mark = "x" if task.done else " "
            flag = "!" * min(task.priority, 3)
            print(f"[{mark}] #{task.id} {flag}{task.title}")
    elif args.command == "done":
        task = store.complete(args.id)
        print(f"已完成 #{task.id}: {task.title}")
    elif args.command == "rm":
        task = store.remove(args.id)
        print(f"已删除 #{task.id}: {task.title}")
    return 0
