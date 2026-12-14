from .base import LLMProvider, LLMRequest, LLMResponse
from .mock_provider import MockProvider
from .gemini_provider import GeminiProvider
from .guard import GuardedProvider


def create_provider(name: str, config: dict, model: str | None = None, mock_mode: bool | None = None) -> LLMProvider:
    if mock_mode is True or name == "mock":
        return MockProvider(model_name=model or "mock-deterministic-v1")
    if name == "gemini":
        gemini_cfg = dict(config.get("gemini", {}))
        if model:
            gemini_cfg["model"] = model
        return GeminiProvider(**gemini_cfg)
    raise ValueError(f"unknown provider '{name}' (available: mock, gemini)")
