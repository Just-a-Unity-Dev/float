import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from classes.modifiers import load_modifiers


class ModifierTests(unittest.TestCase):
    def test_default_scores(self):
        expected = {score: score // 2 - 5 for score in range(31)}
        self.assertEqual(load_modifiers(), expected)

    def test_custom_table_replaces_defaults(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "modifiers.json"
            path.write_text('{"-1": 2, "10": -3, "45": 0}', encoding="utf-8")
            self.assertEqual(load_modifiers(path), {-1: 2, 10: -3, 45: 0})

    def test_invalid_tables(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "modifiers.json"
            for table in ({}, [], {"x": 1}, {"01": 1}, {"2": True}, {"3": 1.5}, {"4": "5"}):
                with self.subTest(table=table), self.assertRaises(ValueError):
                    path.write_text(json.dumps(table), encoding="utf-8")
                    load_modifiers(path)


class ExampleTests(unittest.TestCase):
    def test_example(self):
        x = 0
        self.assertEqual(x, 0)


if __name__ == '__main__':
    unittest.main()
