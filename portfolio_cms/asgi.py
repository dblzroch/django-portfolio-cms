"""ASGI config for portfolio_cms project."""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "portfolio_cms.settings")

application = get_asgi_application()  # pragma: no cover
