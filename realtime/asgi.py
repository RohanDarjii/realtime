"""
ASGI config for realtime project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from django.urls import path, re_path
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'realtime.settings')
from chat.consumer import mainconsumer
application = get_asgi_application()
ws_patterns = [
        path(r"ws/main/", mainconsumer.as_asgi()),
]
application = ProtocolTypeRouter({
    'websocket': (
        (
            URLRouter(ws_patterns)
        )
    ),
})