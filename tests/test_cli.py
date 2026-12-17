import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]


def run(*args):
    return subprocess.run([sys.executable, '-m', 'studytrack', *map(str, args)],
                          cwd=ROOT, capture_output=True, encoding='utf-8',
                          env={**os.environ, 'PYTHONUTF8': '1'})


def test_cli_add_then_list_chinese(tmp_path):
    file = tmp_path / 'tasks.json'
    result = run('--file', file, 'add', '复习 Git', '--subject', '学习')
    assert result.returncode == 0
    result = run('--file', file, 'list')
    assert result.returncode == 0
    assert '复习 Git' in result.stdout


def test_cli_validation_has_a_clear_error(tmp_path):
    result = run('--file', tmp_path / 'tasks.json', 'add', '   ')
    assert result.returncode == 2
    assert 'Title must not be empty' in result.stderr
    assert 'Traceback' not in result.stderr


def test_cli_exports_markdown(tmp_path):
    output = tmp_path / 'reports' / 'progress.md'
    result = run('--file', tmp_path / 'tasks.json', 'report', '--output', output)
    assert result.returncode == 0
    assert '学习进度' in output.read_text(encoding='utf-8')
