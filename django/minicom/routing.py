from django.urls import re_path

from minicom.consumers import ChatConsumer

websocket_urlpatterns = [
    re_path(r'ws/chat/(?P<email>[^/]+)/$', ChatConsumer.as_asgi()),
]
