# pyrefly: ignore [missing-import]
import jinja2

class PromptManager:
    def __init__(self, templates_dir: str):
        """
        Initialize the PromptManager with a directory c ontaining Jinja2 templates.
        You should set up a jinja2.Environment with a FileSystemLoader.
        """
        # TODO: Setup Jinja2 Environment
        pass
        
    def get_prompt(self, prompt_name: str, version: str, **kwargs) -> str:
        """
        Load the prompt template `{prompt_name}_{version}.j2` from the templates_dir.
        Render it using the provided keyword arguments (kwargs) and return the string.
        """
        # TODO: Implement template loading and rendering
        pass
