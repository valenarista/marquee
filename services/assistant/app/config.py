from pydantic import Field

from dcicflix_shared.config import BaseServiceSettings, LlmSettings


class Settings(BaseServiceSettings, LlmSettings):
    service_name: str = "assistant"
    recommender_url: str = "http://recommender:8000"
    # Compartida por traducción y chat. En Ollama local conviene <= 4;
    # con proveedores externos puede subir según la cuota de la API.
    llm_concurrency: int = Field(default=2, ge=1, le=16)
