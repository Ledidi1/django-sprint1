"""Статические страницы и общее оформление."""
from django.urls import reverse


def test_about_page(client):
    """«О проекте» рендерится своим шаблоном."""
    response = client.get(reverse('pages:about'))
    assert 'pages/about.html' in [t.name for t in response.templates]
    assert 'О проекте' in response.content.decode()


def test_rules_page(client):
    """«Правила» рендерится своим шаблоном."""
    response = client.get(reverse('pages:rules'))
    assert 'pages/rules.html' in [t.name for t in response.templates]
    assert 'Правила' in response.content.decode()


def test_header_links_pages(client):
    """В шапке есть ссылки на ленту, «О проекте» и «Правила»."""
    content = client.get(reverse('blog:index')).content.decode()
    assert 'href="/"' in content
    assert 'href="/pages/about/"' in content
    assert 'href="/pages/rules/"' in content
