"""Unit tests for NOVELFORGE natural-language routing suite."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent


class RoutingTests(unittest.TestCase):
    def test_routing_schema_and_all_cases_pass(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "run-routing-tests.py"), "--json"],
            capture_output=True,
            text=True,
            check=False,
        )
        data = json.loads(proc.stdout)
        self.assertEqual(
            proc.returncode,
            0,
            msg=f"Routing failures ({data['failed']}/{data['total_cases']}): {json.dumps(data['failures'], indent=2)}",
        )
        self.assertGreaterEqual(data["total_cases"], 30)
        self.assertEqual(data["failed"], 0)


if __name__ == "__main__":
    unittest.main()
