from typing import Literal

from pydantic import SecretStr, field_validator
from pydantic_settings import BaseSettings

ReasoningEffort = Literal["none", "minimal", "low", "medium", "high"]


class BaseServiceSettings(BaseSettings):
    """Configuración común. Cada servicio la extiende en su `app/config.py`."""

    service_name: str
    log_level: str = "INFO"
    mongo_uri: str
    mongo_db: str = "dcicflix"


class BrokerServiceSettings(BaseServiceSettings):
    """Para los servicios que hablan con RabbitMQ (el assistant no)."""

    rabbitmq_url: str


class LlmSettings(BaseSettings):
    """Para los servicios que usan el LLM (curator y assistant): se combina con las de
    arriba. Con `LLM_BASE_URL` y `LLM_API_KEY` se cambia a un proveedor externo
    compatible con OpenAI (D2)."""

    llm_base_url: str = "http://ollama:11434"
    llm_model: str = "llama3.2:3b"
    llm_api_key: SecretStr | None = None
    llm_timeout_s: float = 300
    llm_reasoning_effort: ReasoningEffort | None = None
    llm_send_temperature: bool = True

    @field_validator("llm_api_key", mode="before")
    @classmethod
    def _blank_api_key_to_none(cls, value: object) -> object:
        # Docker Compose pasa "" cuando la variable opcional no está definida en `.env`.
        if isinstance(value, str) and not value.strip():
            return None
        return value

    @field_validator("llm_reasoning_effort", mode="before")
    @classmethod
    def _normalize_reasoning_effort(cls, value: object) -> object:
        if isinstance(value, str):
            cleaned = value.strip().lower()
            return cleaned or None
        return value
