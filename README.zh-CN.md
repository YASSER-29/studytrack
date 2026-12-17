# StudyTrack 学习任务管理器

作者：**Yasser 叶健** · GitHub：**YASSER-29**

[English README](README.md) · [在线示例](https://yasser-29.github.io/studytrack/)

## 项目目标

使用 Python 命令行管理学习任务，并通过 Git 和 GitHub 记录开发、测试与发布过程。

## 功能

- 添加任务、科目和截止日期。
- 按完成状态或科目筛选任务。
- 完成或删除任务。
- 使用 UTF-8 JSON 保存中文和英文内容。
- 导出 Markdown 学习进度报告。
- 使用自动化测试和 GitHub Actions 检查修改。

## 环境与安装

需要 Python 3.11 或更新版本。应用运行时只使用 Python 标准库。

```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements-dev.txt
```

上面的激活命令用于 Windows Git Bash。Linux 或 macOS 使用 `source .venv/bin/activate`。

## 使用示例

```bash
python -m studytrack add "复习 Git 分支" --subject 计算机
python -m studytrack list
python -m studytrack done 1
python -m studytrack list --status pending
python -m studytrack report --output data/progress.md
```

本地任务默认保存在 `data/tasks.json`，该目录不会被提交到 Git。
删除任务后，任务编号不会重新分配给其他任务。
空标题和无效日期会显示错误信息；损坏的数据文件不会被自动覆盖。

## 测试与网站

```bash
python -m pytest -q
python -m tools.build_site --input examples/demo.json --output docs
```

网站使用公开示例数据生成静态展示，不是个人考勤记录，也不提供在线编辑功能。
项目使用 MIT 许可证，详细设计参见 `DESIGN.md`。
