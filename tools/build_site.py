'''Build a static demonstration from explicitly supplied sample data.'''
import argparse
from html import escape
from pathlib import Path
from studytrack.storage import TaskStore, render_markdown


def build_site(source, output):
    tasks = TaskStore(source).list()
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    completed = sum(task['done'] for task in tasks)
    total = len(tasks)
    percent = round(100 * completed / total) if total else 0
    rows = []
    for task in tasks:
        values = [task['id'], task['title'], task['subject'], task['due'] or '-',
                  'Done 已完成' if task['done'] else 'Pending 待完成']
        rows.append('<tr>' + ''.join('<td>' + escape(str(v)) + '</td>' for v in values) + '</tr>')
    html = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>StudyTrack 学习任务管理器</title>
  <style>
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; background: #f3f6fb; color: #15243a; font: 16px/1.65 system-ui, sans-serif; }}
    main {{ max-width: 1050px; margin: auto; padding: 48px 24px; }}
    .eyebrow {{ color: #3158a8; font-weight: 700; letter-spacing: .06em; }}
    h1 {{ font-size: clamp(2rem, 6vw, 3.2rem); line-height: 1.2; }}
    .summary {{ background: white; border: 1px solid #d8e1ef; padding: 24px; border-radius: 12px; }}
    progress {{ width: 100%; height: 22px; accent-color: #3158a8; }}
    .table-wrap {{ overflow-x: auto; background: white; border: 1px solid #d8e1ef; border-radius: 12px; }}
    table {{ border-collapse: collapse; width: 100%; min-width: 620px; }}
    th, td {{ padding: 14px 16px; text-align: left; border-bottom: 1px solid #e5eaf2; }}
    th {{ background: #eaf0fa; }}
    a {{ color: #244b9b; }}
    footer {{ margin-top: 32px; color: #50617a; }}
  </style>
</head>
<body>
<main>
  <p class="eyebrow">YASSER 叶健 · GIT AND GITHUB PROJECT</p>
  <h1>StudyTrack<br><span lang="zh-CN">学习任务管理器</span></h1>
  <p>A Python command-line study planner with persistent storage, automated tests and bilingual documentation.</p>
  <p lang="zh-CN">支持任务管理、JSON 数据保存、进度报告和自动化测试。</p>
  <section class="summary" aria-labelledby="progress-title">
    <h2 id="progress-title">Demonstration progress 示例进度</h2>
    <p>Sample data only. This is a product demonstration, not a student attendance record.</p>
    <p>{completed} of {total} sample tasks complete · {percent}%</p>
    <progress max="100" value="{percent}" aria-label="Sample task completion">{percent}%</progress>
  </section>
  <h2>Sample tasks 示例任务</h2>
  <div class="table-wrap"><table>
    <thead><tr><th>ID</th><th>Task 任务</th><th>Subject 科目</th><th>Deadline</th><th>Status 状态</th></tr></thead>
    <tbody>{''.join(rows)}</tbody>
  </table></div>
  <h2>How it works</h2>
  <p>Add and filter tasks in the terminal, save them as UTF-8 JSON, and export a Markdown report. The website is a static snapshot of the supplied sample file; it does not edit your local tasks.</p>
  <p><a href="https://github.com/YASSER-29/studytrack">Source and setup</a> ·
     <a href="https://github.com/YASSER-29/studytrack/actions">Automated checks</a> ·
     <a href="https://github.com/YASSER-29/studytrack/blob/main/README.zh-CN.md">中文说明</a> ·
     <a href="report.md">Sample Markdown report</a></p>
  <footer>StudyTrack · Yasser 叶健 · Python standard library application · MIT License</footer>
</main>
</body>
</html>
'''
    (output / 'index.html').write_text(html, encoding='utf-8')
    (output / 'report.md').write_text(render_markdown(tasks), encoding='utf-8')
    (output / '.nojekyll').touch()
    return output / 'index.html'


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', default='examples/demo.json')
    parser.add_argument('--output', default='docs')
    args = parser.parse_args()
    print(build_site(args.input, args.output))
