"""Статика проекта находится и раздаётся Django."""
from django.contrib.staticfiles import finders
from django.urls import reverse


def test_stylesheet_found():
    """Стили проекта лежат в static/css/style.css."""
    assert finders.find('css/style.css')


def test_logo_found():
    """Логотип проекта лежит в static/img/logo.png."""
    assert finders.find('img/logo.png')


def test_favicon_found():
    """Иконка сайта лежит в static/img/fav/favicon.ico."""
    assert finders.find('img/fav/favicon.ico')


def test_templates_use_static_tag(client):
    """Шаблон подключает статику через {% static %}."""
    content = client.get(reverse('blog:index')).content.decode()
    assert '/static/css/style.css' in content
    assert '/static/img/logo.png' in content
