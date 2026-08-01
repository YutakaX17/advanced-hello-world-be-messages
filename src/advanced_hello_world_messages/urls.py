from django.urls import path

from .views import MessageListCreateView

app_name = "advanced_hello_world_messages"

urlpatterns = [
    path("v1/messages", MessageListCreateView.as_view(), name="messages"),
]
