from rest_framework import generics

from .models import Message
from .serializers import MessageSerializer


class MessageListCreateView(generics.ListCreateAPIView[Message]):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer
