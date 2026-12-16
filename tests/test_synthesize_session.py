import tempfile
import unittest
from pathlib import Path

import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import synthesize_session


class SynthesizeSessionTests(unittest.TestCase):
    def test_synthesizes_chat_dump_and_infers_metadata(self):
        raw = """[6:50 AM]Ged: Hank eats a mushroom
[6:51 AM]Bradymac: Dr. Phil theme plays
Maybe use this in S03E12."""
        markdown = synthesize_session.synthesize(
            raw,
            date_value="2026-12-16",
            source_label="chat.txt",
        )
        self.assertIn("title:", markdown)
        self.assertIn("  - Ged", markdown)
        self.assertIn("  - Bradymac", markdown)
        self.assertIn("  - S03E12", markdown)
        self.assertIn("## Synthesized Takeaways", markdown)
        self.assertIn("- Ged: Hank eats a mushroom", markdown)

    def test_synthesizes_json(self):
        plain, title = synthesize_session.to_plain_text(
            '{"title":"Cousins riff","episode":"S03E01","ideas":["silent boots","Nicolas Cage"]}'
        )
        self.assertIsNone(title)
        self.assertIn("Cousins riff", plain)
        self.assertIn("- silent boots", plain)

    def test_slug_and_episode_parsing(self):
        self.assertEqual(synthesize_session.slug("Cousins & Lore"), "cousins-lore")
        self.assertEqual(
            synthesize_session.parse_csv_episodes("s03e01, S03E12"),
            ["S03E01", "S03E12"],
        )

    def test_writes_explicit_output(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "session.md"
            output.write_text(
                synthesize_session.synthesize(
                    "- Raw idea",
                    date_value="2026-12-16",
                    topic="Test Session",
                ),
                encoding="utf-8",
            )
            self.assertIn("Test Session", output.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
