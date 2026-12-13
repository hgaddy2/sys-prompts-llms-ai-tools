import tempfile
import unittest
from pathlib import Path

from src.prompt_loader import get_prompt_text, load_prompt, parse_frontmatter
from scripts.update_readme import INDEX_END, INDEX_START, update_readme


PROMPT_PATH = "prompts/coding/react-gemini-assistant.md"


class PromptLoaderTests(unittest.TestCase):
    def test_load_prompt_parses_metadata_and_strips_body(self):
        prompt = load_prompt(PROMPT_PATH)

        self.assertEqual(prompt["metadata"]["title"], "React 18+ TypeScript Coding Assistant")
        self.assertEqual(prompt["metadata"]["target_model"], "gemini-2.5-pro")
        self.assertEqual(prompt["metadata"]["temperature"], 0.2)
        self.assertEqual(prompt["metadata"]["tags"], ["react", "typescript", "esm", "tailwind"])
        self.assertTrue(prompt["system_prompt"].startswith("You are an expert coding assistant"))
        self.assertEqual(prompt["system_prompt"], prompt["system_prompt"].strip())

    def test_get_prompt_text_returns_only_system_prompt(self):
        prompt = load_prompt(PROMPT_PATH)

        self.assertEqual(get_prompt_text(PROMPT_PATH), prompt["system_prompt"])
        self.assertNotIn("target_model:", get_prompt_text(PROMPT_PATH))

    def test_parse_frontmatter_rejects_missing_required_fields(self):
        with self.assertRaisesRegex(ValueError, "Missing required frontmatter fields"):
            parse_frontmatter("---\ntitle: Incomplete\n---\nBody")

    def test_update_readme_replaces_marked_section_with_categorized_index(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            prompts_dir = root / "prompts"
            category_dir = prompts_dir / "coding"
            category_dir.mkdir(parents=True)
            (category_dir / "example.md").write_text(
                "---\ntitle: Example\ndescription: A sample | prompt\n"
                "target_model: test-model\ntemperature: 0\n"
                "tags:\n  - example\n---\nPrompt body\n",
                encoding="utf-8",
            )
            readme_path = root / "README.md"
            readme_path.write_text(
                f"Before\n{INDEX_START}\nstale content\n{INDEX_END}\nAfter\n",
                encoding="utf-8",
            )

            updated = update_readme(readme_path, prompts_dir)

            self.assertIn("### Coding", updated)
            self.assertIn("[Example](prompts/coding/example.md)", updated)
            self.assertIn("A sample \\| prompt", updated)
            self.assertNotIn("stale content", updated)
            self.assertTrue(updated.startswith("Before\n"))
            self.assertTrue(updated.endswith("After\n"))
            self.assertEqual(update_readme(readme_path, prompts_dir), updated)


if __name__ == "__main__":
    unittest.main()
