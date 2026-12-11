import llm
from llm_vuto import VUTO_API_BASE, VUTO_MODEL_ID, AsyncVutoChat, VutoChat


def test_vuto_model_registered():
    model = llm.get_model("vuto-2")
    assert isinstance(model, VutoChat)
    assert model.model_id == VUTO_MODEL_ID
    assert model.model_name == VUTO_MODEL_ID
    assert model.api_base == VUTO_API_BASE
    assert model.needs_key == "vuto"
    assert model.key_env_var == "VUTO_API_KEY"
    assert model.supports_tools is True
    assert model.supports_schema is True


def test_vuto_aliases_and_async():
    assert llm.get_model("vuto").model_id == VUTO_MODEL_ID
    assert llm.get_model("vuto/vuto-2").model_id == VUTO_MODEL_ID
    async_model = llm.get_async_model("vuto-2")
    assert isinstance(async_model, AsyncVutoChat)
    assert async_model.api_base == VUTO_API_BASE
