import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
README_PATH = ROOT / "README.md"
PROMPTS_DIR = ROOT / "prompts"
INDEX_START = "<!-- PROMPT_INDEX_START -->"
INDEX_END = "<!-- PROMPT_INDEX_END -->"

sys.path.insert(0, str(ROOT))
from src.prompt_loader import parse_frontmatter


def _markdown_cell(value):
    return re.sub(r"\s+", " ", str(value)).replace("|", r"\|")


def render_index(prompts_dir, readme_dir):
    grouped = {}
    for prompt_file in sorted(Path(prompts_dir).rglob("*.md")):
        metadata, _ = parse_frontmatter(prompt_file.read_text(encoding="utf-8"))
        relative_path = prompt_file.relative_to(readme_dir).as_posix()
        category = prompt_file.relative_to(prompts_dir).parts[0]
        grouped.setdefault(category, []).append((metadata, relative_path))

    sections = []
    for category in sorted(grouped):
        sections.extend(
            [
                f"### {_markdown_cell(category.replace('-', ' ').replace('_', ' ').title())}",
                "",
                "| Prompt | Description | Target model | Tags |",
                "| --- | --- | --- | --- |",
            ]
        )
        for metadata, relative_path in grouped[category]:
            title = _markdown_cell(metadata["title"])
            description = _markdown_cell(metadata["description"])
            target_model = _markdown_cell(metadata["target_model"])
            tags = _markdown_cell(", ".join(str(tag) for tag in metadata["tags"]))
            sections.append(
                f"| [{title}]({relative_path}) | {description} | {target_model} | {tags} |"
            )
        sections.append("")

    if not sections:
        return "_No prompts found._"
    return "\n".join(sections).rstrip()


def update_readme(readme_path=README_PATH, prompts_dir=PROMPTS_DIR):
    readme_path = Path(readme_path)
    readme = readme_path.read_text(encoding="utf-8")
    if readme.count(INDEX_START) != 1 or readme.count(INDEX_END) != 1:
        raise ValueError("README.md must contain exactly one pair of prompt index markers")
    start = readme.index(INDEX_START) + len(INDEX_START)
    end = readme.index(INDEX_END)
    if end < start:
        raise ValueError("Prompt index end marker must follow its start marker")

    index = render_index(prompts_dir, readme_path.parent)
    updated = readme[:start] + "\n\n" + index + "\n\n" + readme[end:]
    if updated != readme:
        readme_path.write_text(updated, encoding="utf-8")
    return updated


if __name__ == "__main__":
    update_readme()
