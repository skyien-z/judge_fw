import yaml
from jinja2 import Template

class PromptTemplate:
    def __init__(self, path):
        with open(path) as f:
            data = yaml.safe_load(f)
        self.name = data["name"]
        self.system_prompt = data["system_prompt"]
        self.user_prompt = data["user_prompt"]
        self.temperature = data.get("temperature", 0.0)
        self.max_tokens = data.get("max_tokens", 400)
    
    def render_baseline(self, regulation_name, regulation_text):
        tmpl = Template(self.user_prompt)
        return tmpl.render(regulation_name=regulation_name, regulation_text=regulation_text)

    def render(self, regulation_name, regulation_text, statute_names, statute_text=""):
        if statute_text is None:
            statute_text = "Statute text currently not available. Use what you know for it."
        tmpl = Template(self.user_prompt)
        return tmpl.render(regulation_name=regulation_name, regulation_text=regulation_text,
                           statute_names=statute_names, statute_text=statute_text)