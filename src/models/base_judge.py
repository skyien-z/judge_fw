from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime

@dataclass
class JudgeResult:
    file_id: str
    model_used: str
    raw_response: str
    parsed_scores: dict
    prompt_name: str
    timestamp: str = datetime.now().isoformat()

class BaseJudge(ABC):
    """Abstract interface for all judge implementations."""
    def __init__(self, name, model):

        self.name = name
        self.model = model

    @abstractmethod
    def generate(self, messages: list, greedy_generation: bool) -> str:
        pass

    def parse(self, response: str) -> str:
        return response
    
    def score(self, regulation_id, regulation_text, statute_names, statute_text, prompt_template):
        user_prompt = prompt_template.render(regulation_id, regulation_text, statute_names, statute_text)
        messages=[
            {"role": "system", "content": prompt_template.system_prompt},
            {"role": "user", "content": user_prompt}
        ]

        response = self.generate(messages, True)
        return JudgeResult(
            file_id="",  # Will be set by caller
            model_used=self.name,
            raw_response=response,
            parsed_scores=self.parse(response),
            prompt_name=prompt_template.name
        )
    # regulation_id,Regulation Title,Text,Authorizing Statute/Authority,Authorizing Statute Text,Is Statutorily Required (Y/N),Is Policy Required (Y/N)
    def score_baseline(self, regulation_id, regulation_text, prompt_template):
        user_prompt = prompt_template.render_baseline(regulation_id, regulation_text)
        messages=[
            {"role": "system", "content": prompt_template.system_prompt},
            {"role": "user", "content": user_prompt}
        ]

        response = self.generate(messages, True)
        return JudgeResult(
            file_id="",  # Will be set by caller
            model_used=self.name,
            raw_response=response,
            parsed_scores=self.parse(response),
            prompt_name=prompt_template.name
        )

def get_model(model_cfg, env) -> BaseJudge:
    model_type = model_cfg["model_type"]
    if model_type == "vllm":
        from src.models import VllmJudge
        print(model_cfg)
        return VllmJudge(model_path=model_cfg["model_path"], num_gpus=model_cfg["num_gpus"])
    elif model_type == "sandbox":
        from src.models import SandboxJudge
        return SandboxJudge(api_key=env["sandbox_api_key"])
    elif model_type == "sglang":
        from src.models import SglangJudge
        return SglangJudge(num_gpus=model_cfg["num_gpus"])
    elif model_type == "gemini":
        from src.models import GeminiJudge
        return GeminiJudge(api_key=env["gemini_api_key"])
    else:
        raise ValueError(f"Unknown model type: {model_type}")