import json
import re
import os
import subprocess
import sys
import unittest

from markets import build_notebooks, run_notebooks as runner


def code_cells(nb):
    return [c for c in nb['cells'] if c['cell_type'] == 'code']


def with_learner(nb, make_body):
    """Copy of nb whose learner cells are replaced by make_body(stub_source, solution_source)."""
    nb = json.loads(json.dumps(nb))
    cells = code_cells(nb)
    for i, cell in enumerate(cells):
        source = ''.join(cell['source'])
        if source.startswith('# Learner cell'):
            solution = next(''.join(c['source']) for c in cells[i:]
                            if ''.join(c['source']).startswith('# Worked solution'))
            cell['source'] = make_body(source, solution).splitlines(True)
    return nb


def solution_as_learner(stub, solution):
    """A learner who writes the worked solution."""
    learner = re.search(r'def (my_\w+)', stub).group(1)
    defs = re.split(r'\n(?=assert |for |print\()', solution)[0]
    target = re.findall(r'def (solution_\w+)', defs)[-1]
    return f'{defs}\n{learner} = {target}'


def wrong_learner(stub, solution):
    """A learner whose answer is always wrong."""
    learner = re.search(r'def (my_\w+)', stub).group(1)
    return f'def {learner}(*args):\n    return "WRONG"'


class NotebookTest(unittest.TestCase):
    def test_notebooks_are_generated_from_source(self):
        for name in build_notebooks.NOTEBOOKS:
            self.assertEqual(runner.load(name), json.loads(json.dumps(build_notebooks.build(name))),
                             f'{name}: rerun build_notebooks')

    def test_notebooks_are_clean(self):
        for name in runner.NOTEBOOKS:
            self.assertEqual(runner.lint(runner.load(name)), [], name)

    def test_notebooks_run_top_to_bottom_from_their_folder(self):
        for name in runner.NOTEBOOKS:
            cells, out = runner.execute(name)
            self.assertGreater(cells, 5, name)
            pending = out.count(': NOT ATTEMPTED')
            self.assertGreater(pending, 0, name)
            self.assertEqual(pending, out.count('(solution): PASSED'), name)

    def test_learner_solutions_pass_and_wrong_answers_fail(self):
        original = runner.load
        try:
            for name in runner.NOTEBOOKS:
                solved = with_learner(original(name), solution_as_learner)
                runner.load = lambda n, nb=solved: nb
                cells, out = runner.execute(name)
                self.assertEqual(out.count(': NOT ATTEMPTED'), 0, name)
                self.assertEqual(out.count(': PASSED'), 2 * out.count('(solution): PASSED'), name)
                wrong = with_learner(original(name), wrong_learner)
                runner.load = lambda n, nb=wrong: nb
                with self.assertRaises(RuntimeError, msg=name) as ctx:
                    runner.execute(name)
                self.assertIn('AssertionError', str(ctx.exception))
        finally:
            runner.load = original

    def test_field_guide_matches_offline_replays(self):
        guide = (runner.ROOT / 'README.md').read_text(encoding='utf-8').split('## Technical field guide\n', 1)[1]
        entries = re.findall(r'^\d+\. \[(\d\d) · [^\n]+?\]\(notebooks/([^/)]+\.ipynb)\).*?\n +\*\*Replay checkpoint:\*\* `([^`\n]+)`', guide, re.M)
        catalog = (runner.ROOT / 'pathways.js').read_text(encoding='utf-8')
        expected = [slug + '.ipynb' for slug, _, _ in json.loads(catalog.removeprefix('const pathways = ').strip().removesuffix(';'))]
        self.assertEqual([name for _, name, _ in entries], expected)
        for number, name, checkpoint in entries:
            with self.subTest(name=name):
                self.assertTrue(name.startswith(number + '-'))
                self.assertIn(checkpoint, runner.execute(name)[1])

    def test_dispute_input_cannot_grant_access(self):
        name = '37-dispute-intake.ipynb'
        if not (runner.NOTEBOOK_DIR / name).exists():
            self.skipTest('partial preview')
        cells = code_cells(runner.load(name))
        namespace = {}
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            exec(''.join(cells[0]['source']), namespace)
            namespace['turns'][-1] = ('D03', 2)
            self.assertIsNone(namespace['retrieve']('D03', 2))
            for cell in cells[1:3]:
                exec(''.join(cell['source']), namespace)
            exec(''.join(cells[3]['source']).split('for name in')[0], namespace)
            self.assertEqual(namespace['batch']('guarded')['gate'], 'HOLD')

    def test_sdk_rejects_reordering_before_manifest_definition(self):
        name = '44-evaluation-sdk.ipynb'
        if not (runner.NOTEBOOK_DIR / name).exists():
            self.skipTest('partial preview')
        cells = code_cells(runner.load(name))
        namespace = {}
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            exec(''.join(cells[0]['source']), namespace)
            namespace['rows'].reverse()
            exec(''.join(cells[1]['source']), namespace)
            with self.assertRaisesRegex(ValueError, 'case order'):
                exec(''.join(cells[2]['source']), namespace)
            namespace['project'].evaluators.create_version.assert_not_called()

    def test_optimized_interpreter_rejects_execution(self):
        result = subprocess.run([sys.executable, '-B', '-m', 'markets.run_notebooks', runner.NOTEBOOKS[0]],
                                cwd=runner.ROOT, capture_output=True, text=True,
                                env=dict(os.environ, PYTHONOPTIMIZE='1'))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Assertions disabled', result.stdout)

    def test_lint_catches_outputs_and_identifiers(self):
        nb = {'nbformat': 4, 'nbformat_minor': 5, 'cells': [
            {'id': 'a', 'cell_type': 'code', 'source': ['x = 1'], 'outputs': [{'text': '1'}], 'execution_count': 1},
            {'id': 'b', 'cell_type': 'markdown', 'source': ['id ' + '-'.join('0' * n for n in (8, 4, 4, 4, 12))]}]}
        self.assertEqual(len(runner.lint(nb)), 2)
        nb['cells'][1]['id'] = 'a'
        self.assertIn('cell ids missing, invalid or duplicated', runner.lint(nb))


if __name__ == '__main__':
    unittest.main()
