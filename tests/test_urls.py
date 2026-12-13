"""Маршруты проекта и их имена."""
import pytest
from django.urls import reverse


def test_index_url():
    """Корень сайта — лента публикаций."""
    assert reverse('blog:index') == '/'


def test_post_detail_url():
    """Страница публикации: /posts/<id>/."""
    assert reverse('blog:post_detail', args=[0]) == '/posts/0/'


def test_category_posts_url():
    """Страница категории: /category/<slug>/."""
    assert reverse('blog:category_posts', args=['travel']) == (
        '/category/travel/'
    )


def test_about_url():
    """Страница «О проекте»."""
    assert reverse('pages:about') == '/pages/about/'


def test_rules_url():
    """Страница «Правила»."""
    assert reverse('pages:rules') == '/pages/rules/'


@pytest.mark.parametrize('url', [
    '/',
    '/posts/0/',
    '/posts/2/',
    '/category/travel/',
    '/pages/about/',
    '/pages/rules/',
])
def test_pages_return_200(client, url):
    """Все страницы проекта отвечают кодом 200."""
    assert client.get(url).status_code == 200


def test_unknown_post_returns_404(client):
    """Несуществующая публикация отдаёт 404, а не падает с ошибкой."""
    assert client.get('/posts/999/').status_code == 404


def test_unknown_page_returns_404(client):
    """Неизвестный адрес отдаёт 404."""
    assert client.get('/no-such-page/').status_code == 404
