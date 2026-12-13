"""Конфигурация приложения pages."""
from django.apps import AppConfig


class PagesConfig(AppConfig):
    """Приложение со статическими страницами проекта."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'pages'
    verbose_name = 'Статические страницы'
