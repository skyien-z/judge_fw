from src.models import BaseJudge


class SandboxJudge(BaseJudge):
    def __init__(self, api_key: str):
        super().__init__('gpt5', 'sandbox')
        from portkey_ai import Portkey
        self.client = Portkey(api_key=api_key)

    def generate(self, messages: list, greedy_generation: bool) -> str:
        response = self.client.chat.completions.create(
                model="gpt-5",
                messages=messages
            )
        return response.choices[0].message.content
