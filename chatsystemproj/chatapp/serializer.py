from rest_framework import serializers

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        @property
        def model(self):
            from django.contrib.auth.models import User
            return User
        fields = ('id', 'username', 'password')

    def create(self, validated_data):
        from django.contrib.auth.models import User
        return User.objects.create_user(**validated_data)

class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        @property
        def model(self):
            from django.contrib.auth.models import User
            return User
        fields = ('id', 'username')

class ConversationSerializer(serializers.ModelSerializer):
    participants = UserListSerializer(many=True, read_only=True)

    class Meta:
        @property
        def model(self):
            from .models import Conversation
            return Conversation
        fields = ('id', 'participants', 'created_at')

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        return representation

class MessageSerializer(serializers.ModelSerializer):
    sender = UserListSerializer()
    participants = serializers.SerializerMethodField()

    class Meta:
        @property
        def model(self):
            from .models import Message
            return Message
        fields = ('id', 'conversation', 'sender', 'content', 'timestamp', 'participants')

    def get_participants(self, obj):
        from django.contrib.auth.models import User
        return UserListSerializer(obj.conversation.participants.all(), many=True).data

class CreateMessageSerializer(serializers.ModelSerializer):
    class Meta:
        @property
        def model(self):
            from .models import Message
            return Message
        fields = ('conversation', 'content')
