import os
from typing import Optional

import llm
from llm.default_plugins.openai_models import AsyncChat, Chat

VUTO_API_BASE = "https://vuto.ai/v2"
VUTO_MODEL_ID = "vuto-2"


class VutoChat(Chat):
    needs_key = "vuto"
    key_env_var = "VUTO_API_KEY"

    def __init__(self, model_id: str, model_name: str, api_base: Optional[str] = None):
        super().__init__(
            model_id=model_id,
            model_name=model_name,
            api_base=api_base or os.environ.get("VUTO_API_BASE", VUTO_API_BASE),
            vision=True,
            supports_schema=True,
            supports_tools=True,
        )

    def __str__(self) -> str:
        return f"Vuto: {self.model_id}"


class AsyncVutoChat(AsyncChat):
    needs_key = "vuto"
    key_env_var = "VUTO_API_KEY"

    def __init__(self, model_id: str, model_name: str, api_base: Optional[str] = None):
        super().__init__(
            model_id=model_id,
            model_name=model_name,
            api_base=api_base or os.environ.get("VUTO_API_BASE", VUTO_API_BASE),
            vision=True,
            supports_schema=True,
            supports_tools=True,
        )

    def __str__(self) -> str:
        return f"Vuto: {self.model_id}"


@llm.hookimpl
def register_models(register):
    register(
        VutoChat(model_id=VUTO_MODEL_ID, model_name=VUTO_MODEL_ID),
        AsyncVutoChat(model_id=VUTO_MODEL_ID, model_name=VUTO_MODEL_ID),
        aliases=("vuto", "vuto/vuto-2"),
    )
