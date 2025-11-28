from rest_framework import serializers
from .models import CallSession, Message

class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = "__all__"

class CallSessionSerializer(serializers.ModelSerializer):
    messages = MessageSerializer(many=True)

    class Meta:
        model = CallSession
        fields = ["call_id", "phone_number", "started_at", "messages"]
