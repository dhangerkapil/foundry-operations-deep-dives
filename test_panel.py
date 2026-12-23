import unittest
from pathlib import Path
from build_panel import render


class PanelTest(unittest.TestCase):
    def test_browser_panel_matches_candidate(self):
        self.assertEqual(Path(__file__).with_name('panel.js').read_text(encoding='utf-8'), render())

    def test_capstone_matches_replays(self):
        import build_board
        self.assertEqual(Path(__file__).with_name('board.js').read_text(encoding='utf-8'), build_board.render())
