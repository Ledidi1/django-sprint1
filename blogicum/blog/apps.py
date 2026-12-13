"""Конфигурация приложения blog."""
from django.apps import AppConfig


class BlogConfig(AppConfig):
    """Приложение с публикациями блога."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'blog'
    verbose_name = 'Публикации'
