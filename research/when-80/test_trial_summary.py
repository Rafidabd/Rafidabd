import contextlib
import io
import os
import tempfile
import unittest
from trial_summary import summarize

class TrialSummaryTests(unittest.TestCase):
    def summary(self, csv_text):
        with tempfile.NamedTemporaryFile('w', suffix='.csv', encoding='utf8', delete=False) as f:
            f.write(csv_text)
            path = f.name
        try:
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                summarize(path)
            return output.getvalue()
        finally:
            os.unlink(path)

    def test_blank_template_reports_empty_file(self):
        out=self.summary('participant_code,version,q1,q2,q3,confidence,reason\n')
        self.assertIn('No responses recorded in this file',out)

    def test_two_versions_and_average(self):
        csv='participant_code,version,q1,q2,q3,confidence,reason\nP01,A,B,B,C,4,\nP02,A,A,B,C,2,\nP03,B,B,B,C,5,\n'
        out=self.summary(csv)
        self.assertIn('Version A: n=2; Q1 correct=1/2; mean score=2.50/3',out)
        self.assertIn('Version B: n=1; Q1 correct=1/1; mean score=3.00/3',out)
        self.assertIn('Confidence mean=3.00/5, n=2',out)

    def test_rejects_invalid_version(self):
        with self.assertRaisesRegex(ValueError,'version must be A or B'):
            self.summary('version,q1,q2,q3\nC,B,B,C\n')

    def test_rejects_invalid_confidence(self):
        with self.assertRaisesRegex(ValueError,'confidence must be 1 to 5'):
            self.summary('version,q1,q2,q3,confidence\nA,B,B,C,7\n')

    def test_rejects_bad_header(self):
        with self.assertRaisesRegex(ValueError,'Missing version or question'):
            self.summary('version,q1,q2\nA,B,B\n')

    def test_skips_unanswered_items(self):
        out=self.summary('version,q1,q2,q3,confidence\nB,B,,C,\n')
        self.assertIn('Version B: n=1; Q1 correct=1/1; mean score=2.00/3; skipped answer cells=1',out)

    def test_skipped_items_and_incomplete_sheets_are_different(self):
        out = self.summary('version,q1,q2,q3\nA,B,,\nA,B,B,C\n')
        self.assertIn('skipped answer cells=2', out)
        self.assertIn('sheets missing at least one answer=1', out)

    def test_repeated_code_across_versions(self):
        with self.assertRaisesRegex(ValueError, 'repeated participant code'):
            self.summary('participant_code,version,q1,q2,q3\nP01,A,B,A,C\np01,B,B,B,C\n')

    def test_unquoted_extra_field(self):
        with self.assertRaisesRegex(ValueError, 'more fields than columns'):
            self.summary('version,q1,q2,q3,reason\nA,B,A,C,same,group\n')

if __name__ == '__main__':
    unittest.main()
