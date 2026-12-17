"""JSON-backed storage for a single-user study task manager."""
from datetime import date
from pathlib import Path
import json
import os
import tempfile


class StorageError(Exception):
    """The saved task file cannot be read safely."""


def validate_due(value):
    if value is None:
        return None
    try:
        if date.fromisoformat(value).isoformat() != value:
            raise ValueError
    except (TypeError, ValueError):
        raise ValueError('Deadline must be a valid YYYY-MM-DD date.') from None
    return value


class TaskStore:
    def __init__(self, path='data/tasks.json'):
        self.path = Path(path)

    def _load(self):
        if not self.path.exists():
            return {'next_id': 1, 'tasks': []}
        try:
            data = json.loads(self.path.read_text(encoding='utf-8'))
            if not isinstance(data, dict) or not isinstance(data.get('tasks'), list):
                raise ValueError
            ids = []
            for task in data['tasks']:
                if not isinstance(task, dict):
                    raise ValueError
                if type(task.get('id')) is not int or task['id'] < 1:
                    raise ValueError
                if not isinstance(task.get('title'), str) or not task['title'].strip():
                    raise ValueError
                if not isinstance(task.get('subject'), str):
                    raise ValueError
                if type(task.get('done')) is not bool:
                    raise ValueError
                validate_due(task.get('due'))
                ids.append(task['id'])
            if len(set(ids)) != len(ids):
                raise ValueError
            if type(data.get('next_id')) is not int:
                raise ValueError
            if data['next_id'] <= max(ids, default=0):
                raise ValueError
            return data
        except (OSError, UnicodeError, ValueError, KeyError, TypeError):
            raise StorageError('Cannot read task data; the original file was not changed.') from None

    def _save(self, data):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd, name = tempfile.mkstemp(prefix=self.path.name + '.', suffix='.tmp', dir=self.path.parent)
        try:
            with os.fdopen(fd, 'w', encoding='utf-8', newline='\n') as handle:
                json.dump(data, handle, ensure_ascii=False, indent=2)
                handle.write('\n')
            os.replace(name, self.path)
        finally:
            if os.path.exists(name):
                os.unlink(name)

    def add(self, title, subject='General', due=None):
        if not isinstance(title, str) or not title.strip():
            raise ValueError('Title must not be empty.')
        due = validate_due(due)
        data = self._load()
        task_id = max((task['id'] for task in data['tasks']), default=0) + 1
        task = {'id': task_id, 'title': title.strip(), 'subject': subject.strip() or 'General',
                'due': due, 'done': False}
        data['tasks'].append(task)
        data['next_id'] = task_id + 1
        self._save(data)
        return task.copy()

    def list(self, status='all', subject=None):
        if status not in ('all', 'pending', 'done'):
            raise ValueError('Status must be all, pending or done.')
        tasks = self._load()['tasks']
        if status != 'all':
            tasks = [task for task in tasks if task['done'] == (status == 'done')]
        if subject is not None:
            tasks = [task for task in tasks if task['subject'].casefold() == subject.casefold()]
        return tasks

    def complete(self, task_id):
        data = self._load()
        for task in data['tasks']:
            if task['id'] == task_id:
                task['done'] = True
                self._save(data)
                return task.copy()
        raise ValueError(f'Task #{task_id} does not exist.')

    def delete(self, task_id):
        data = self._load()
        remaining = [task for task in data['tasks'] if task['id'] != task_id]
        if len(remaining) == len(data['tasks']):
            raise ValueError(f'Task #{task_id} does not exist.')
        data['tasks'] = remaining
        self._save(data)


def render_markdown(tasks):
    def clean(value):
        return str(value).replace('|', r'\|').replace('\n', ' ').replace('\r', ' ')
    total = len(tasks)
    done = sum(task['done'] for task in tasks)
    percent = round(100 * done / total) if total else 0
    lines = ['# StudyTrack 学习进度', '',
             f'Total: {total} | Completed: {done} | Progress: {percent}%', '',
             '| ID | Task | Subject | Deadline | Status |',
             '| --- | --- | --- | --- | --- |']
    for task in tasks:
        values = [task['id'], task['title'], task['subject'], task['due'] or '-',
                  'Done 已完成' if task['done'] else 'Pending 待完成']
        lines.append('| ' + ' | '.join(clean(value) for value in values) + ' |')
    return '\n'.join(lines) + '\n'
