"""JSON 文件存储层。"""

from __future__ import annotations

import json
from pathlib import Path

from .models import Task


class JsonStore:
    """把任务列表存到一个 JSON 文件里。"""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.tasks: list[Task] = []
        self.load()

    def load(self) -> None:
        if not self.path.exists():
            self.tasks = []
            return
        raw = json.loads(self.path.read_text(encoding="utf-8") or "[]")
        self.tasks = [Task.from_dict(item) for item in raw]

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = [task.to_dict() for task in self.tasks]
        self.path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    def _next_id(self) -> int:
        return max((task.id for task in self.tasks), default=0) + 1

    def add(self, title: str, priority: int = 0) -> Task:
        task = Task(id=self._next_id(), title=title, priority=priority)
        self.tasks.append(task)
        self.save()
        return task

    def list(self, show_done: bool = True) -> list[Task]:
        return [task for task in self.tasks if show_done or not task.done]

    def complete(self, task_id: int) -> Task:
        for task in self.tasks:
            if task.id == task_id:
                task.done = True
                self.save()
                return task
        raise KeyError(f"没有 id 为 {task_id} 的任务")

    def remove(self, task_id: int) -> Task:
        for index, task in enumerate(self.tasks):
            if task.id == task_id:
                self.tasks.pop(index)
                self.save()
                return task
        raise KeyError(f"没有 id 为 {task_id} 的任务")
