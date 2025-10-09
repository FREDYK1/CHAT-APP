from django.apps import AppConfig


class ChatappConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    # The app lives at /chatsystemproj/chatapp so its import path is just 'chatapp'
    name = 'chatapp'
