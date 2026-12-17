import unittest
from pathlib import Path

class CopyReview(unittest.TestCase):
    def test_review_before_write(self):
        for file in ('assets/preview-shell.html','examples/public-demo/package/preview.html'):
            text=(Path(__file__).resolve().parents[1]/file).read_text(encoding='utf8')
            self.assertLess(text.index('if (!sameVisibleText'),text.index('navigator.clipboard.write('))
            self.assertIn('粘贴后',text)
            self.assertIn('copy-status',text)
