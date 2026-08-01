from advanced_hello_world_core.module import BackendModule

MODULE = BackendModule(
    id="messages",
    django_app="advanced_hello_world_messages",
    urls="advanced_hello_world_messages.urls",
    url_prefix="api/",
)
