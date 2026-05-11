# pyrefly: ignore [missing-import]
import pytest
from prompt_manager import PromptManager

def test_prompt_manager_rendering(tmp_path):
    # Setup dummy templates in a temporary directory
    d = tmp_path / "prompts"
    d.mkdir()
    
    p1 = d / "summary_v1.j2"
    p1.write_text("Summarize this: {{ text }}")
    
    p2 = d / "summary_v2.j2"
    p2.write_text("Summarize this in {{ format }}: {{ text }}")
    
    # Initialize Manager pointing to the temp directory
    manager = PromptManager(templates_dir=str(d))
    
    # Test v1
    v1_rendered = manager.get_prompt("summary", "v1", text="Hello world")
    assert v1_rendered == "Summarize this: Hello world", "Failed to render v1 correctly"
    
    # Test v2
    v2_rendered = manager.get_prompt("summary", "v2", format="bullets", text="Hello world")
    assert v2_rendered == "Summarize this in bullets: Hello world", "Failed to render v2 with multiple variables correctly"

def test_missing_prompt(tmp_path):
    d = tmp_path / "prompts"
    d.mkdir()
    manager = PromptManager(templates_dir=str(d))
    
    # It should raise an exception (usually jinja2.exceptions.TemplateNotFound) when a file is missing
    with pytest.raises(Exception):
        manager.get_prompt("missing", "v1", text="Data")
