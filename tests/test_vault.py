from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import yaml

from check import check


class Vault(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def note(self, name, body="Text", **fields):
        data = dict(id=name.lower(), title=name, kind="concept", status="draft", requires=[])
        data.update(fields)
        (self.root / (name + ".md")).write_text("---\n" + yaml.safe_dump(data) + "---\n" + body)

    def test_links(self):
        self.note("A", "[[B#Law|read]] and [[#Here]]\n## Here\n`[[Ignore]]`\n```\n[[Ignore]]\n```")
        self.note("B", "## Law\n[[A]]")
        self.assertEqual(check(self.root), [])
        self.note("B", "[[Gone]]")
        self.assertIn("A: missing heading B#Law", check(self.root))
        self.assertIn("B: missing target Gone", check(self.root))

    def test_dependencies(self):
        self.note("A", requires=["[[B]]"])
        self.note("B", requires=["[[A]]"])
        self.assertIn("prerequisite cycle", str(check(self.root)))
        self.note("B", status="planned")
        self.assertIn("planned prerequisite", str(check(self.root)))

    def test_identity(self):
        self.note("A")
        self.note("B", id="a", title="Wrong")
        self.assertIn("duplicate id", str(check(self.root)))
        self.assertIn("title must match", str(check(self.root)))

    def test_insert_templates(self):
        for path in Path("wiki/Templates").glob("*.md"):
            content = path.read_text().replace("{{title}}", path.stem).replace('id: ""', 'id: test.' + path.stem.lower())
            (self.root / path.name).write_text(content)
        self.assertEqual(check(self.root), [])


class Odds(unittest.TestCase):
    def test_examples(self):
        def odds(a, b, factor=3, values=(0, 1)):
            def weight(i):
                return (a, b)[i] * sum((3, 1)[v] * (factor if i == v else 1) for v in values)
            return Fraction(weight(0), weight(1))

        self.assertEqual(odds(3, 4), Fraction(5, 4))
        self.assertEqual(odds(3, 4, values=(0,)), Fraction(9, 4))
        self.assertEqual(odds(3, 4, factor=1), Fraction(3, 4))
        self.assertEqual(odds(3, 5), 1)
        self.assertEqual(odds(1, 2), Fraction(5, 6))
