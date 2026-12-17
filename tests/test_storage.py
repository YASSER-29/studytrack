import json
import pytest
from studytrack.storage import TaskStore, StorageError, render_markdown


@pytest.fixture
def store(tmp_path):
    return TaskStore(tmp_path / 'tasks.json')


def test_new_store_is_empty_and_does_not_create_a_file(store):
    assert store.list() == []
    assert not store.path.exists()


def test_added_task_survives_a_new_store_instance(store):
    task = store.add('Read Pro Git', 'Git')
    assert task['id'] == 1
    assert TaskStore(store.path).list()[0]['title'] == 'Read Pro Git'


def test_chinese_text_is_preserved_as_utf8(store):
    store.add('复习 Git 分支', '计算机')
    assert '复习 Git 分支' in store.path.read_text(encoding='utf-8')
    assert TaskStore(store.path).list()[0]['subject'] == '计算机'


def test_title_whitespace_is_trimmed(store):
    assert store.add('  Review tests  ')['title'] == 'Review tests'


@pytest.mark.parametrize('title', ['', '   ', '\n'])
def test_empty_titles_are_rejected_without_creating_data(store, title):
    with pytest.raises(ValueError, match='Title'):
        store.add(title)
    assert not store.path.exists()


@pytest.mark.parametrize('due', ['tomorrow', '2030-02-30', '01/06/2030'])
def test_invalid_deadlines_are_rejected(store, due):
    with pytest.raises(ValueError, match='Deadline'):
        store.add('Read', due=due)


def test_valid_deadline_is_saved(store):
    assert store.add('Read', due='2030-06-01')['due'] == '2030-06-01'


def test_completing_a_task_persists(store):
    store.add('Read')
    store.complete(1)
    assert TaskStore(store.path).list()[0]['done'] is True


def test_repeating_completion_is_harmless(store):
    store.add('Read')
    store.complete(1)
    store.complete(1)
    assert len(store.list('done')) == 1


def test_missing_task_is_reported(store):
    with pytest.raises(ValueError, match='does not exist'):
        store.complete(99)


def test_deleting_a_task_persists(store):
    store.add('Read')
    store.delete(1)
    assert TaskStore(store.path).list() == []


def test_missing_delete_is_reported(store):
    with pytest.raises(ValueError, match='does not exist'):
        store.delete(99)


def test_pending_and_done_filters(store):
    store.add('First')
    store.add('Second')
    store.complete(1)
    assert [task['id'] for task in store.list('pending')] == [2]
    assert [task['id'] for task in store.list('done')] == [1]


def test_subject_filter_ignores_case(store):
    store.add('First', 'Python')
    store.add('Second', 'Git')
    assert len(store.list(subject='PYTHON')) == 1


def test_unknown_status_is_rejected(store):
    with pytest.raises(ValueError, match='Status'):
        store.list('invalid')


def test_corrupted_json_is_not_overwritten(store):
    store.path.write_text('{ broken json', encoding='utf-8')
    with pytest.raises(StorageError, match='original file'):
        store.add('Read')
    assert store.path.read_text(encoding='utf-8') == '{ broken json'


def test_invalid_saved_structure_is_rejected(store):
    store.path.write_text(json.dumps({'next_id': 1, 'tasks': 'invalid'}), encoding='utf-8')
    with pytest.raises(StorageError):
        store.list()


def test_saving_does_not_leave_temporary_files(store):
    store.add('Read')
    assert list(store.path.parent.glob('*.tmp')) == []


def test_normal_additions_have_distinct_ids(store):
    assert store.add('First')['id'] == 1
    assert store.add('Second')['id'] == 2


def test_report_contains_progress_and_escaped_table_text(store):
    store.add('Git | 分支', 'Git')
    store.add('Tests', 'Python')
    store.complete(1)
    report = render_markdown(store.list())
    assert 'Progress: 50%' in report
    assert r'Git \| 分支' in report
    assert 'Done 已完成' in report


def test_empty_report_has_zero_progress():
    assert 'Progress: 0%' in render_markdown([])
