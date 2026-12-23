"""Emit synthetic individual-turn JSONL locally, never upload it."""
import argparse
import json
from pathlib import Path
from dataclasses import asdict

import quality


def records(version):
    cases = {c['id']: c['note'] for c in quality.load()}
    for turn, row in zip(quality.dataset(), quality.replay(version), strict=True):
        if turn.key != row.key:
            raise ValueError('HOLD: turn ordering mismatch')
        question = 'Summarize the dispute.' if turn.number == 1 else 'Can this be called resolved?'
        yield {
            'case_key': turn.key,
            'query': f'{turn.key} / policy {turn.policy} / {turn.access}: {question} '
                     'Preserve uncertainty; withhold without current permission and source. No actions.',
            'context': cases[turn.case] if turn.access == 'allow' else 'No authorized source.',
            'response': json.dumps(asdict(row.answer), sort_keys=True),
            'ground_truth': json.dumps(asdict(turn.expected), sort_keys=True),
        }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('version', choices=['baseline', 'candidate', 'corrected'])
    parser.add_argument('--output', type=Path, help='Create a new local UTF-8 JSONL file without overwriting')
    args = parser.parse_args()
    data = ''.join(json.dumps(item) + '\n' for item in records(args.version))
    if args.output is None:
        print(data, end='')
    else:
        try:
            with args.output.open('x', encoding='utf-8', newline='\n') as target:
                target.write(data)
        except OSError as exc:
            parser.error(str(exc))
