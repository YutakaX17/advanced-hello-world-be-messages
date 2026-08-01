import pytest
from django.urls import reverse
from rest_framework.test import APIClient

from advanced_hello_world_messages.models import Message

pytestmark = pytest.mark.django_db


def test_message_is_persisted_and_serialized() -> None:
    response = APIClient().post(
        reverse("advanced_hello_world_messages:messages"),
        {"text": "  Hello modular world  "},
        format="json",
    )

    assert response.status_code == 201
    assert response.json()["text"] == "Hello modular world"
    assert Message.objects.get().text == "Hello modular world"


def test_blank_message_is_rejected() -> None:
    response = APIClient().post(
        reverse("advanced_hello_world_messages:messages"),
        {"text": "   "},
        format="json",
    )

    assert response.status_code == 400
    assert Message.objects.count() == 0


def test_messages_are_listed_newest_first() -> None:
    Message.objects.create(text="first")
    Message.objects.create(text="second")

    response = APIClient().get(reverse("advanced_hello_world_messages:messages"))

    assert response.status_code == 200
    assert [item["text"] for item in response.json()] == ["second", "first"]


def test_existing_table_name_is_preserved() -> None:
    assert Message._meta.db_table == "advanced_hello_world_core_message"


def test_message_string_is_its_text() -> None:
    assert str(Message(text="Hello")) == "Hello"
