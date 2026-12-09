import argparse
import json
from pathlib import Path

DEFAULT_PATH = Path('data/records.jsonl')
PUBLIC_FIELDS = ('id', 'name', 'status')


def list_records(path=DEFAULT_PATH, status=None):
    with Path(path).open(encoding='utf-8') as source:
        rows = (json.loads(line) for line in source if line.strip())
        return [
            {field: row[field] for field in PUBLIC_FIELDS}
            for row in rows
            if status is None or row['status'] == status
        ]


def main():
    parser = argparse.ArgumentParser(description='List public records')
    parser.add_argument('--path', type=Path, default=DEFAULT_PATH)
    parser.add_argument('--status', choices=('active', 'archived'))
    args = parser.parse_args()
    print(json.dumps(list_records(args.path, args.status), ensure_ascii=False))


if __name__ == '__main__':
    main()
