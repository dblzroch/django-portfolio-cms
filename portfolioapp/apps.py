"""App configuration for portfolioapp."""

from django.apps import AppConfig


class PortfolioappConfig(AppConfig):
    """Configuration for the portfolioapp application."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "portfolioapp"
    verbose_name = "Portfolio"
