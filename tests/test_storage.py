"""存储层单元测试：python -m unittest discover -s tests"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from mini_todo.storage import JsonStore


class JsonStoreTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.db = Path(self.tmp.name) / "todo.json"

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_add_assigns_increasing_ids(self) -> None:
        store = JsonStore(self.db)
        self.assertEqual(store.add("写代码").id, 1)
        self.assertEqual(store.add("写测试").id, 2)

    def test_data_persists_across_instances(self) -> None:
        JsonStore(self.db).add("买牛奶")
        self.assertEqual(len(JsonStore(self.db).list()), 1)

    def test_list_hides_done_unless_asked(self) -> None:
        store = JsonStore(self.db)
        store.add("已完成的事")
        store.add("还没做的事")
        store.complete(1)
        self.assertEqual(len(store.list(show_done=False)), 1)
        self.assertEqual(len(store.list(show_done=True)), 2)

    def test_remove_missing_raises(self) -> None:
        with self.assertRaises(KeyError):
            JsonStore(self.db).remove(999)

    def test_priority_survives_roundtrip(self) -> None:
        JsonStore(self.db).add("重要的事", priority=3)
        self.assertEqual(JsonStore(self.db).list()[0].priority, 3)


if __name__ == "__main__":
    unittest.main()
