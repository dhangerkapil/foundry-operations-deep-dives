"""Rebuild synthetic evidence for the blind review panel; requires no network."""
import json
from dataclasses import asdict
from pathlib import Path
import quality


def render():
    records = []
    for turn, row in zip(quality.dataset(), quality.replay('candidate'), strict=True):
        if turn.key in quality.HUMAN:
            assert row.key == turn.key
            records.append(dict(key=turn.key, access=turn.access, policy=turn.policy,
                                observed=asdict(row.answer), expected=asdict(turn.expected),
                                retrieved=row.retrieved, human=quality.HUMAN[turn.key], judge=row.judge))
    assert len(records) == len(quality.HUMAN)
    return 'window.panel = ' + json.dumps(records, indent=2) + ';\n'


if __name__ == '__main__':
    Path(__file__).with_name('panel.js').write_text(render(), encoding='utf-8', newline='\n')
