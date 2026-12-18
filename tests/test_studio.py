import json
import tempfile
import unittest
from pathlib import Path
from studio import build_prompt, load_presets, append_history, read_history


class StudioTests(unittest.TestCase):
    def setUp(self):
        self.preset = load_presets()["cinematic"]

    def test_prompt_includes_subject_and_ratio(self):
        brief = build_prompt("a ship", self.preset, aspect_ratio="5:2")
        self.assertIn("a ship", brief)
        self.assertIn("5:2", brief)

    def test_empty_subject_rejected(self):
        with self.assertRaises(ValueError):
            build_prompt("   ", self.preset)

    def test_invalid_ratio_rejected(self):
        with self.assertRaises(ValueError):
            build_prompt("ship", self.preset, aspect_ratio="99:1")

    def test_history_round_trip(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "history.jsonl"
            record = {"timestamp": "2026-01-01T00:00:00Z", "preset": "cinematic", "subject": "ship", "estimated_cost_usd": 0.2}
            append_history(record, path)
            self.assertEqual(read_history(path), [record])

    def test_presets_have_required_fields(self):
        for preset in load_presets().values():
            self.assertTrue(all(key in preset for key in ("goal", "composition", "lighting", "details")))


if __name__ == "__main__":
    unittest.main()
