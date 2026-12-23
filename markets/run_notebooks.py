"""Execute notebooks/01-04 without Jupyter: every code cell, in order, in one fresh
plain-Python namespace per notebook, with notebooks/ as the working directory.

    python -B -m markets.run_notebooks            # all four
    python -B -m markets.run_notebooks 03-quality.ipynb

Also checks each notebook is clean (nbformat 4, no outputs or execution counts, no
local paths or identifiers). Exit status is non-zero on any failure.
"""

import contextlib
import io
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTEBOOK_DIR = ROOT / 'notebooks'
NOTEBOOKS = ('01-economics.ipynb', '02-security.ipynb', '03-quality.ipynb', '04-local.ipynb')
FORBIDDEN = (
    re.compile(r'[A-Za-z]:\\\\?Users', re.I),  # local Windows paths
    re.compile(r'/home/|/Users/'),
    re.compile(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b', re.I),  # tenant/subscription ids
    re.compile(r'https?://[^\s)]*\.(azure\.com|windows\.net|azurewebsites\.net)', re.I),  # live endpoints
    re.compile(r'(api[_-]?key|secret|password|token)\s*=', re.I),
)


def load(name):
    return json.loads((NOTEBOOK_DIR / name).read_text(encoding='utf-8'))


def lint(nb):
    """Return a list of problems that would make a notebook unfit for release."""
    problems = []
    if nb.get('nbformat') != 4 or nb.get('nbformat_minor', 0) < 5:
        problems.append('not nbformat 4.5+')
    ids = [cell.get('id') for cell in nb.get('cells', [])]
    if len(set(ids)) != len(ids) or not all(isinstance(i, str) and re.fullmatch(r'[A-Za-z0-9_-]{1,64}', i)
                                            for i in ids):
        problems.append('cell ids missing, invalid or duplicated')
    for i, cell in enumerate(nb.get('cells', [])):
        if cell.get('cell_type') == 'code' and (cell.get('outputs') or cell.get('execution_count') is not None):
            problems.append(f'cell {i} has stored output')
        source = ''.join(cell.get('source', []))
        problems += [f'cell {i} matches forbidden pattern {p.pattern!r}' for p in FORBIDDEN if p.search(source)]
    return problems


def execute(name, quiet=True):
    """Run all code cells; return (cells_run, captured_stdout). Raises on the first failing cell."""
    if not __debug__:
        raise RuntimeError('Assertions disabled: restart without -O and unset PYTHONOPTIMIZE')
    nb = load(name)
    namespace = {'__name__': '__main__'}
    previous, saved_path = os.getcwd(), list(sys.path)
    buffer = io.StringIO()
    count = 0
    try:
        os.chdir(NOTEBOOK_DIR)
        with contextlib.redirect_stdout(buffer if quiet else sys.stdout):
            for i, cell in enumerate(nb['cells']):
                if cell['cell_type'] != 'code':
                    continue
                source = ''.join(cell['source'])
                try:
                    exec(compile(source, f'{name}[cell {i}]', 'exec'), namespace)
                except Exception as exc:
                    raise RuntimeError(f'{name} cell {i} failed: {type(exc).__name__}: {exc}') from exc
                count += 1
    finally:
        os.chdir(previous)
        sys.path[:] = saved_path
    return count, buffer.getvalue()


def main(argv=None):
    names = (argv if argv is not None else sys.argv[1:]) or NOTEBOOKS
    failed = False
    for name in names:
        problems = lint(load(name))
        try:
            cells, out = execute(name)
            passed, pending = out.count(': PASSED'), out.count(': NOT ATTEMPTED')
            status = 'ok' if not problems else 'LINT'
            if not cells:
                raise RuntimeError('No executable cells')
            report = (f'{passed} checks passed, {pending} learner exercises pending'
                      if name in NOTEBOOKS else 'completed with assertions enabled')
            if name not in NOTEBOOKS and pending:
                report += f', {pending} learner exercises pending'
            print(f'{status:4} {name}: {cells} code cells, {report}')
        except RuntimeError as exc:
            print(f'FAIL {name}: {exc}')
            failed = True
        for problem in problems:
            print(f'     {problem}')
        failed = failed or bool(problems)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
