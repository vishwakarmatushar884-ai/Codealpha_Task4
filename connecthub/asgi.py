import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'connecthub.settings')
django.setup()

from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.security.websocket import AllowedHostsOriginValidator
from connecthub.middleware import JWTAuthMiddlewareStack
import chat.routing
import whiteboard.routing
import meetings.routing

application = ProtocolTypeRouter({
    'http': get_asgi_application(),
    'websocket': AllowedHostsOriginValidator(
        JWTAuthMiddlewareStack(
            URLRouter(
                chat.routing.websocket_urlpatterns +
                whiteboard.routing.websocket_urlpatterns +
                meetings.routing.websocket_urlpatterns
            )
        )
    ),
})
