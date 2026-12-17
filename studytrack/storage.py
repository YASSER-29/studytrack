from pathlib import Path

class StorageError(Exception):
    pass

class TaskStore:
    def __init__(self, path='data/tasks.json'):
        self.path = Path(path)
    def add(self, title, subject='General', due=None):
        raise NotImplementedError('Task storage has not been implemented yet.')
    def list(self, status='all', subject=None):
        raise NotImplementedError('Task storage has not been implemented yet.')
    def complete(self, task_id):
        raise NotImplementedError('Task storage has not been implemented yet.')
    def delete(self, task_id):
        raise NotImplementedError('Task storage has not been implemented yet.')

def render_markdown(tasks):
    raise NotImplementedError('Reporting has not been implemented yet.')
