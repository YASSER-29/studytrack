from studytrack.storage import TaskStore


def test_deleted_highest_id_is_never_reused(tmp_path):
    store = TaskStore(tmp_path / 'tasks.json')
    first = store.add('First task')
    second = store.add('Second task')
    store.delete(second['id'])
    third = TaskStore(store.path).add('Third task')
    assert third['id'] > second['id'] > first['id']
