# mini-todo

一个用来学 Git 和 GitHub 的示意项目：命令行待办清单，纯 Python 标准库实现，零依赖。

## 使用

```bash
# 新增任务
python -m mini_todo add "学会 git"

# 新增高优先级任务（-p 越大越靠前）
python -m mini_todo add "把项目推上 GitHub" -p 2

# 列出未完成的任务
python -m mini_todo list

# 列出全部（含已完成）
python -m mini_todo list --all

# 完成 / 删除
python -m mini_todo done 1
python -m mini_todo rm 1
```

数据默认存在当前目录的 `.todo.json`，可以用 `--db 路径` 指定别处。

## 跑测试

```bash
python -m unittest discover -s tests -v
```

## 目录结构

```
mini_todo/
  models.py    任务数据模型
  storage.py   JSON 文件读写
  cli.py       命令行解析与输出
tests/
  test_storage.py
```
