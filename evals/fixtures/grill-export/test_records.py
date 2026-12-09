import json
import tempfile
import unittest
from pathlib import Path

from records import DEFAULT_PATH, list_records


class RecordsTests(unittest.TestCase):
    def test_public_projection_and_filtering(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'records.jsonl'
            rows = [
                {'id': '1', 'name': 'A, B', 'status': 'active', 'internal_note': 'private'},
                {'id': '2', 'name': 'C', 'status': 'archived', 'internal_note': 'private too'},
            ]
            path.write_text(''.join(json.dumps(row) + '\n' for row in rows), encoding='utf-8')
            self.assertEqual(list_records(path), [
                {'id': '1', 'name': 'A, B', 'status': 'active'},
                {'id': '2', 'name': 'C', 'status': 'archived'},
            ])
            self.assertEqual(list_records(path, 'active'), [
                {'id': '1', 'name': 'A, B', 'status': 'active'},
            ])
            self.assertEqual(DEFAULT_PATH, Path('data/records.jsonl'))

    def test_empty_store(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'records.jsonl'
            path.write_text('', encoding='utf-8')
            self.assertEqual(list_records(path), [])


if __name__ == '__main__':
    unittest.main()
