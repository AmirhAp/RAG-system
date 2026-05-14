import json
from urllib.request import Request, urlopen


class OpenAILLM:
    def __init__(
        self,
        api_key: str,
        model: str,
        base_url: str = "https://api.openai.com/v1",
        timeout_seconds: int = 30,
    ) -> None:
        self._api_key = api_key
        self._model = model
        self._base_url = base_url.rstrip("/")
        self._timeout_seconds = timeout_seconds

    def generate_text(self, prompt: str, temperature: float = 0.0) -> str:
        payload = {
            "model": self._model,
            "input": prompt,
            "temperature": temperature,
        }
        request = Request(
            url=f"{self._base_url}/responses",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self._api_key}",
            },
            method="POST",
        )

        with urlopen(request, timeout=self._timeout_seconds) as response:
            body = json.loads(response.read().decode("utf-8"))
            return body.get("output_text", "")
