"""Tests for scripts/sinbo_cmm_inspection.py — python -m unittest discover -s tests"""

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import sinbo_cmm_inspection as sci  # noqa: E402


class TestStackTol(unittest.TestCase):
    def test_stack(self):
        r = sci.stack([0.1, 0.1, 0.05])
        self.assertAlmostEqual(r["worst_case_half_band"], 0.25)
        self.assertAlmostEqual(r["rss_half_band"], 0.15, places=3)

    def test_tol(self):
        self.assertEqual(sci.tol(45.6, "m")["deviation"], 0.3)

    def test_tol_boundary(self):
        self.assertEqual(sci.tol(120, "m")["deviation"], 0.3)
        self.assertEqual(sci.tol(120.1, "m")["deviation"], 0.5)

    def test_class_v_small(self):
        self.assertIsNone(sci.tol(2, "v"))


class TestGaugeSample(unittest.TestCase):
    def test_gauge_ok(self):
        r = sci.gauge(0.1, 0.005)
        self.assertEqual(r["verdict"], "ok")
        self.assertAlmostEqual(r["uncertainty_ratio_pct"], 5.0)

    def test_gauge_too_loose(self):
        r = sci.gauge(0.1, 0.02)
        self.assertEqual(r["verdict"], "too loose")
        self.assertTrue(r["warnings"])

    def test_sample(self):
        r = sci.sample(500)
        self.assertEqual(r["code"], "L")
        self.assertEqual(r["sample_size"], 32)

    def test_sample_large(self):
        r = sci.sample(10000)
        self.assertEqual(r["code"], "P")


class TestCLI(unittest.TestCase):
    def test_stack_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sci.main(["stack", "--items", "0.1", "0.1", "0.05", "--json"])
        self.assertEqual(rc, 0)
        self.assertAlmostEqual(json.loads(buf.getvalue())["worst_case_half_band"], 0.25)

    def test_checklist(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sci.main(["checklist"])
        self.assertEqual(rc, 0)
        self.assertIn("IN-01", buf.getvalue())


if __name__ == "__main__":
    unittest.main()