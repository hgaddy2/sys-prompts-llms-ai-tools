<a href="https://discord.gg/NwzrWErdMU" target="_blank">
  <img src="https://img.shields.io/discord/1402660735833604126?label=LeaksLab%20Discord&logo=discord&style=for-the-badge" alt="LeaksLab Discord" />
</a>


<a href="https://trendshift.io/repositories/14084" target="_blank"><img src="https://trendshift.io/api/badge/repositories/14084" alt="x1xhlol%2Fsystem-prompts-and-models-of-ai-tools | Trendshift" style="width: 250px; height: 55px;" width="250" height="55"/></a>


[![Build Status](https://app.cloudback.it/badge/x1xhlol/system-prompts-and-models-of-ai-tools)](https://cloudback.it)
[![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/x1xhlol/system-prompts-and-models-of-ai-tools)

---

## Security Notice for AI Startups

> **Warning:** If you're an AI startup, make sure your data is secure. Exposed prompts or AI models can easily become a target for hackers.

> **Important:** Interested in securing your AI systems?  
> Check out **[ZeroLeaks](https://zeroleaks.ai/)**, a service designed to help startups **identify and secure** prompt injection and system prompt extraction risks.

---

## Prompt Library

Browse prompts by category below. Each prompt is a Markdown file with YAML metadata at the top and the copy-ready system prompt in its body.

### Copy a prompt manually

1. Open a prompt from the index.
2. In GitHub's rendered view, select and copy the prompt text below the YAML frontmatter. The frontmatter is metadata and is not part of the system prompt.

### Prompt index

<!-- PROMPT_INDEX_START -->

### Coding

| Prompt | Description | Target model | Tags |
| --- | --- | --- | --- |
| [React 18+ TypeScript Coding Assistant](prompts/coding/react-gemini-assistant.md) | Builds and reviews modern React applications with TypeScript, ESM, and Tailwind CSS. | gemini-2.5-pro | react, typescript, esm, tailwind |

<!-- PROMPT_INDEX_END -->

### Load prompts in Python

The loader uses only the Python standard library. Run these examples from the repository root; install the SDK for the provider you intend to use.

#### Google GenAI

```python
from google import genai
from google.genai import types

from src.prompt_loader import get_prompt_text, load_prompt

prompt_path = "prompts/coding/react-gemini-assistant.md"
system_prompt = get_prompt_text(prompt_path)
metadata = load_prompt(prompt_path)["metadata"]
client = genai.Client()
response = client.models.generate_content(
    model=metadata["target_model"],
    contents="Create a typed React component for a searchable list.",
    config=types.GenerateContentConfig(
        system_instruction=system_prompt,
        temperature=metadata["temperature"],
    ),
)
print(response.text)
```

#### LiteLLM

```python
import litellm

from src.prompt_loader import get_prompt_text, load_prompt

prompt_path = "prompts/coding/react-gemini-assistant.md"
system_prompt = get_prompt_text(prompt_path)
metadata = load_prompt(prompt_path)["metadata"]
response = litellm.completion(
    model="gpt-4.1",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": "Create a typed React component for a searchable list."},
    ],
    temperature=metadata["temperature"],
)
print(response.choices[0].message.content)
```

#### OpenAI

```python
from openai import OpenAI

from src.prompt_loader import get_prompt_text, load_prompt

prompt_path = "prompts/coding/react-gemini-assistant.md"
system_prompt = get_prompt_text(prompt_path)
metadata = load_prompt(prompt_path)["metadata"]
client = OpenAI()
response = client.chat.completions.create(
    model="gpt-4.1",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": "Create a typed React component for a searchable list."},
    ],
    temperature=metadata["temperature"],
)
print(response.choices[0].message.content)
```

To pass only the system prompt text, use `get_prompt_text("prompts/coding/react-gemini-assistant.md")`. Use `load_prompt(...)` when you also need its model and other metadata.

---

## Support the Project

If you find this collection valuable and appreciate the effort involved in obtaining and sharing these insights, please consider supporting the project.

You can show your support via:

- **Cryptocurrency:**  
  - **BTC:** `bc1q7zldmzjwspnaa48udvelwe6k3fef7xrrhg5625`  
  - **LTC:** `LRWgqwEYDwqau1WeiTs6Mjg85NJ7m3fsdQ`  
  - **ETH:** `0x3f844B2cc3c4b7242964373fB0A41C4fdffB192A`
- **Patreon:** https://patreon.com/lucknite
- **Ko-fi:** https://ko-fi.com/lucknite

Thank you for your support!

---

# Sponsors

Sponsor the most comprehensive repository of AI system prompts and reach thousands of developers.

[Get Started](mailto:lucasvalbuena@pm.me)

---

## Roadmap & Feedback

> Open an issue.

> **Latest Update:** 12/07/2026

---

## Connect With Me

- **X:** [Lucknite](https://x.com/Lucknite)
- **Discord**: `x1xhlol`
- **Email**: `lucasvalbuena@pm.me`

**Drop a star if you find this useful!**
