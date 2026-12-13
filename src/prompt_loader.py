import json
import re
from pathlib import Path


PROMPTS_ROOT = Path(__file__).resolve().parents[1]
FRONTMATTER_RE = re.compile(
    r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)(.*)\Z",
    re.DOTALL,
)
KEY_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*):(?:[ \t]*(.*))?$")
REQUIRED_FIELDS = ("title", "description", "target_model", "temperature", "tags")


def _parse_scalar(value):
    value = value.strip()
    if not value:
        return ""
    if value.startswith('"'):
        return json.loads(value)
    if value.startswith("'") and value.endswith("'"):
        return value[1:-1].replace("''", "'")
    if value.startswith("[") and value.endswith("]"):
        contents = value[1:-1].strip()
        if not contents:
            return []
        try:
            parsed = json.loads(value)
            if isinstance(parsed, list):
                return parsed
        except json.JSONDecodeError:
            pass
        return [_parse_scalar(item) for item in re.split(r",\s*", contents)]
    if value in ("true", "false", "null"):
        return json.loads(value)
    try:
        return json.loads(value)
    except json.JSONDecodeError:
        return value


def parse_frontmatter(text):
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError("Prompt must start with YAML frontmatter delimited by ---")

    lines = match.group(1).splitlines()
    metadata = {}
    index = 0
    while index < len(lines):
        line = lines[index]
        index += 1
        if not line.strip():
            continue
        field = KEY_RE.match(line)
        if not field:
            raise ValueError(f"Invalid frontmatter line: {line}")

        key, value = field.groups()
        if key in metadata:
            raise ValueError(f"Duplicate frontmatter field: {key}")
        if value is None or not value.strip():
            items = []
            while index < len(lines) and re.match(r"^[ \t]+-\s*", lines[index]):
                item = re.sub(r"^[ \t]+-\s*", "", lines[index], count=1)
                items.append(_parse_scalar(item))
                index += 1
            metadata[key] = items if items else ""
        else:
            metadata[key] = _parse_scalar(value)

    missing = [field for field in REQUIRED_FIELDS if field not in metadata]
    if missing:
        raise ValueError(f"Missing required frontmatter fields: {', '.join(missing)}")
    if not isinstance(metadata["tags"], list):
        raise ValueError("Frontmatter field 'tags' must be a YAML list")
    return metadata, match.group(2).strip()


def load_prompt(relative_path: str) -> dict:
    prompt_path = (PROMPTS_ROOT / relative_path).resolve()
    try:
        prompt_path.relative_to(PROMPTS_ROOT)
    except ValueError:
        raise ValueError("Prompt path must be inside the repository")
    text = prompt_path.read_text(encoding="utf-8")
    metadata, system_prompt = parse_frontmatter(text)
    return {"system_prompt": system_prompt, "metadata": metadata}


def get_prompt_text(relative_path: str) -> str:
    return load_prompt(relative_path)["system_prompt"]
