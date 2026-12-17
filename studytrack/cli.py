"""Command-line interface for StudyTrack."""
import argparse
from pathlib import Path
import sys
from . import __version__
from .storage import TaskStore, StorageError, render_markdown


def main(argv=None):
    parser = argparse.ArgumentParser(description='StudyTrack 学习任务管理器')
    parser.add_argument('--version', action='version', version='StudyTrack ' + __version__)
    parser.add_argument('--file', default='data/tasks.json', help='Path to the task JSON file')
    commands = parser.add_subparsers(dest='command', required=True)
    add = commands.add_parser('add', help='Add a study task')
    add.add_argument('title')
    add.add_argument('--subject', default='General')
    add.add_argument('--due')
    listing = commands.add_parser('list', help='List and filter tasks')
    listing.add_argument('--status', choices=['all', 'pending', 'done'], default='all')
    listing.add_argument('--subject')
    for name in ['done', 'delete']:
        command = commands.add_parser(name)
        command.add_argument('id', type=int)
    report = commands.add_parser('report', help='Export a Markdown report')
    report.add_argument('--output')
    args = parser.parse_args(argv)
    store = TaskStore(args.file)
    try:
        if args.command == 'add':
            task = store.add(args.title, args.subject, args.due)
            print(f"Added #{task['id']}: {task['title']}")
        elif args.command == 'list':
            tasks = store.list(args.status, args.subject)
            if not tasks:
                print('No matching tasks.')
            for task in tasks:
                state = 'x' if task['done'] else ' '
                print(f"#{task['id']} [{state}] {task['subject']} | {task['due'] or '-'} | {task['title']}")
        elif args.command == 'done':
            task = store.complete(args.id)
            print(f"Completed #{task['id']}: {task['title']}")
        elif args.command == 'delete':
            store.delete(args.id)
            print(f'Deleted #{args.id}.')
        else:
            result = render_markdown(store.list())
            if args.output:
                output = Path(args.output)
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_text(result, encoding='utf-8')
                print(f'Wrote {output}')
            else:
                print(result, end='')
        return 0
    except (ValueError, StorageError, OSError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
