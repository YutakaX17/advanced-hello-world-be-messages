from advanced_hello_world_messages.module import MODULE


def test_module_metadata_uses_backend_contract() -> None:
    assert MODULE.id == "messages"
    assert MODULE.django_app == "advanced_hello_world_messages"
    assert MODULE.urls == "advanced_hello_world_messages.urls"
