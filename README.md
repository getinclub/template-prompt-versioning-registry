# Jinja2 Prompt Registry

## Objective
Hard-coding long prompt strings into your Python files is a bad practice. It clutters your business logic and makes it incredibly difficult to A/B test or version control your prompts.

In production, prompts are treated like standalone software assets.

Your task is to build a `PromptManager` class that:
1. Loads prompt templates from external `.j2` (Jinja2) files in a `prompts/` directory.
2. Supports **Versioning** by convention (e.g., `get_prompt('summary', version='v2')` loads `summary_v2.j2`).
3. Implements **Variable Interpolation** by safely injecting Python dictionaries (`**kwargs`) into the Jinja template placeholders.

## Instructions
1. Open `prompt_manager.py`.
2. Implement the `__init__` function to configure the `jinja2.Environment` pointing to the provided `templates_dir`.
3. Implement `get_prompt(prompt_name, version, **kwargs)` to load the correct file and render it with the provided variables.
4. Run tests using `pytest` to verify your manager.

## Setup
```bash
pip install -r requirements.txt
```

## Running Tests
```bash
pytest test_prompt_manager.py
```
