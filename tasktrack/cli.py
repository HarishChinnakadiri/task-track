import argparse

from .models import Task, next_id, sort_tasks
from .storage import load_tasks, save_tasks


def cmd_add(args):
    tasks = load_tasks(args.file)
    task = Task(id=next_id(tasks), title=args.title, priority=args.priority, tags=args.tag or [])
    tasks.append(task)
    save_tasks(tasks, args.file)
    print(f"Added task {task.id}: {task.title}")


def cmd_list(args):
    tasks = load_tasks(args.file)
    if not args.all:
        tasks = [t for t in tasks if not t.done]
    for t in sort_tasks(tasks):
        mark = "x" if t.done else " "
        tags = f" [{', '.join(t.tags)}]" if t.tags else ""
        print(f"[{mark}] {t.id:>3}  ({t.priority}) {t.title}{tags}")


def cmd_done(args):
    tasks = load_tasks(args.file)
    task = next((t for t in tasks if t.id == args.id), None)
    if task is None:
        print(f"No task with id {args.id}")
        return
    task.done = True
    save_tasks(tasks, args.file)
    print(f"Completed task {args.id}")


def build_parser():
    p = argparse.ArgumentParser(prog="tasktrack")
    p.add_argument("--file", default=None, help="path to the tasks JSON file")
    sub = p.add_subparsers(dest="command", required=True)

    a = sub.add_parser("add", help="add a task")
    a.add_argument("title")
    a.add_argument("--priority", choices=["low", "medium", "high"], default="medium")
    a.add_argument("--tag", action="append")
    a.set_defaults(func=cmd_add)

    l = sub.add_parser("list", help="list tasks")
    l.add_argument("--all", action="store_true", help="include completed tasks")
    l.set_defaults(func=cmd_list)

    d = sub.add_parser("done", help="mark a task complete")
    d.add_argument("id", type=int)
    d.set_defaults(func=cmd_done)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.file is None:
        from .storage import DEFAULT_PATH
        args.file = DEFAULT_PATH
    args.func(args)


if __name__ == "__main__":
    main()
