"""Представления: контекст, шаблоны и порядок публикаций."""
from django.urls import reverse

from blog.views import posts


def template_names(response):
    """Имена шаблонов, которые участвовали в рендере ответа."""
    return [template.name for template in response.templates]


def test_index_uses_templates(client):
    """Главная страница рендерится через blog/index.html и base.html."""
    response = client.get(reverse('blog:index'))
    assert 'blog/index.html' in template_names(response)
    assert 'base.html' in template_names(response)


def test_index_context_posts_newest_first(client):
    """В контекст главной передаётся posts[::-1]."""
    response = client.get(reverse('blog:index'))
    assert response.context['posts'] == posts[::-1]


def test_index_outputs_posts_newest_first(client):
    """На странице последняя публикация идёт раньше первой."""
    content = client.get(reverse('blog:index')).content.decode()
    newest = content.index('25 октября 1659 года')
    oldest = content.index('30 сентября 1659 года')
    assert newest < oldest


def test_index_shows_full_post_text(client):
    """В ленте выводится текст публикации целиком."""
    content = client.get(reverse('blog:index')).content.decode()
    assert 'несчастный Робинзон Крузо' in content


def test_post_detail_returns_post(client):
    """Страница поста получает нужный словарь в контекст."""
    response = client.get(reverse('blog:post_detail', args=[1]))
    assert response.status_code == 200
    assert response.context['post'] == posts[1]
    assert 'blog/detail.html' in template_names(response)


def test_post_detail_shows_full_text(client):
    """На странице поста виден полный текст."""
    response = client.get(reverse('blog:post_detail', args=[1]))
    assert 'построить баркас' in response.content.decode()


def test_category_page_shows_slug(client):
    """На странице категории выводится slug из URL."""
    response = client.get(reverse('blog:category_posts', args=['personal']))
    assert 'blog/category.html' in template_names(response)
    assert 'Публикации в категории personal' in response.content.decode()


def test_category_slug_is_passed_to_context(client):
    """Slug категории доступен в контексте шаблона."""
    response = client.get(reverse('blog:category_posts', args=['travel']))
    assert response.context['category_slug'] == 'travel'
