import json
from tools.build_site import build_site


def test_site_escapes_task_content_and_does_not_change_input(tmp_path):
    source = tmp_path / 'demo.json'
    data = {'next_id': 2, 'tasks': [
        {'id': 1, 'title': '<script>test</script>', 'subject': '学习', 'due': None, 'done': False}
    ]}
    source.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
    before = source.read_bytes()
    page = build_site(source, tmp_path / 'site')
    html = page.read_text(encoding='utf-8')
    assert '&lt;script&gt;test&lt;/script&gt;' in html
    assert '<script>test</script>' not in html
    assert 'Sample data only' in html
    assert source.read_bytes() == before


def test_site_handles_empty_sample_data(tmp_path):
    source = tmp_path / 'empty.json'
    source.write_text('{"next_id": 1, "tasks": []}', encoding='utf-8')
    page = build_site(source, tmp_path / 'site')
    assert '0 of 0 sample tasks complete' in page.read_text(encoding='utf-8')
