import os
import logging
import httpx

from abc import ABC, abstractmethod

logger = logging.getLogger(__name__)


class LLMUnavailable(Exception):
    pass


class LLMClient(ABC):

    @abstractmethod
    def complete(self, messages: list[dict]) -> str:
        pass


class GroqClient(LLMClient):

    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        self.model = os.getenv("GROQ_MODEL")
        self.url = "https://api.groq.com/openai/v1/chat/completions"

    def complete(self, messages: list[dict]) -> str:

        if not self.api_key or not self.model:
            raise LLMUnavailable("Configuration IA manquante.")

        try:
            response = httpx.post(
                self.url,
                headers={
                    "Authorization": f"Bearer {self.api_key}"
                },
                json={
                    "model": self.model,
                    "messages": messages,
                    "max_completion_tokens": 512
                },
                timeout=15.0
            )

            response.raise_for_status()

            content = response.json()["choices"][0]["message"]["content"]

            if not isinstance(content, str) or not content.strip():
                raise LLMUnavailable("Réponse IA invalide.")

            return content

        except (httpx.HTTPError, KeyError, IndexError, ValueError, TypeError) as exc:
            logger.error("Erreur Groq : %s", type(exc).__name__)

            raise LLMUnavailable(
                "Service IA temporairement indisponible."
            ) from None