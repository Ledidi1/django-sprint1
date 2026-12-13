from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.generic import CreateView

from core.constants import POSTS_BY_PAGE

from .forms import (
    CommentForm,
    PostForm,
    RegistrationForm,
    UserEditForm,
)
from .models import Category, Comment, Post

User = get_user_model()


def get_posts(posts=None, published_only=True):
    """Дополняет набор постов числом комментариев и сортирует его.

    Если published_only=True, оставляет только посты, опубликованные
    для всех посетителей: снятые с публикации посты, посты с будущей
    датой и посты из снятых с публикации категорий отбрасываются.
    """
    if posts is None:
        posts = Post.objects.all()
    if published_only:
        posts = posts.filter(
            is_published=True,
            pub_date__lte=timezone.now(),
            category__is_published=True,
        )
    return posts.select_related(
        'author', 'category', 'location'
    ).annotate(
        comment_count=Count('comments')
    ).order_by(*Post._meta.ordering)


def paginate(request, posts):
    """Возвращает одну страницу пагинатора для набора постов."""
    paginator = Paginator(posts, POSTS_BY_PAGE)
    return paginator.get_page(request.GET.get('page'))


def index(request):
    """Главная страница с опубликованными постами."""
    page_obj = paginate(request, get_posts())
    return render(request, 'blog/index.html', {'page_obj': page_obj})


def category_posts(request, category_slug):
    """Страница опубликованной категории и её постов."""
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True,
    )
    page_obj = paginate(request, get_posts(category.posts))
    return render(request, 'blog/category.html', {
        'category': category,
        'page_obj': page_obj,
    })


def profile(request, username):
    """Страница пользователя со всеми его публикациями."""
    profile_user = get_object_or_404(User, username=username)
    page_obj = paginate(
        request,
        get_posts(
            profile_user.posts,
            published_only=request.user != profile_user,
        ),
    )
    return render(request, 'blog/profile.html', {
        'profile': profile_user,
        'page_obj': page_obj,
    })


def post_detail(request, post_id):
    """Страница публикации с формой и списком комментариев."""
    post = get_object_or_404(Post, id=post_id)
    if post.author != request.user:
        post = get_object_or_404(get_posts(), id=post_id)
    comments = post.comments.select_related('author')
    form = CommentForm()
    return render(request, 'blog/detail.html', {
        'post': post,
        'comments': comments,
        'form': form,
    })


@login_required
def create_post(request):
    """Создание публикации авторизованным пользователем."""
    form = PostForm(request.POST or None, request.FILES or None)
    if not form.is_valid():
        return render(request, 'blog/create.html', {'form': form})
    post = form.save(commit=False)
    post.author = request.user
    post.save()
    return redirect('blog:profile', username=request.user.username)


@login_required
def edit_post(request, post_id):
    """Редактирование публикации её автором."""
    post = get_object_or_404(Post, id=post_id)
    if post.author != request.user:
        return redirect('blog:post_detail', post_id=post.id)
    form = PostForm(
        request.POST or None,
        request.FILES or None,
        instance=post,
    )
    if not form.is_valid():
        return render(request, 'blog/create.html', {'form': form})
    form.save()
    return redirect('blog:post_detail', post_id=post.id)


@login_required
def delete_post(request, post_id):
    """Удаление публикации её автором или администратором."""
    post = get_object_or_404(Post, id=post_id)
    if post.author != request.user and not request.user.is_staff:
        return redirect('blog:post_detail', post_id=post.id)
    if request.method == 'POST':
        post.delete()
        return redirect('blog:index')
    form = PostForm(instance=post)
    return render(request, 'blog/create.html', {'form': form})


@login_required
def add_comment(request, post_id):
    """Добавление комментария к публикации."""
    post = get_object_or_404(Post, id=post_id)
    if request.method != 'POST':
        return redirect('blog:post_detail', post_id=post.id)
    form = CommentForm(request.POST)
    if not form.is_valid():
        comments = post.comments.select_related('author')
        return render(request, 'blog/detail.html', {
            'post': post,
            'comments': comments,
            'form': form,
        })
    comment = form.save(commit=False)
    comment.post = post
    comment.author = request.user
    comment.save()
    return redirect('blog:post_detail', post_id=post.id)


@login_required
def edit_comment(request, post_id, comment_id):
    """Редактирование комментария его автором."""
    comment = get_object_or_404(
        Comment,
        id=comment_id,
        post_id=post_id,
    )
    if comment.author != request.user:
        return redirect('blog:post_detail', post_id=comment.post_id)
    form = CommentForm(request.POST or None, instance=comment)
    if not form.is_valid():
        return render(request, 'blog/comment.html', {
            'form': form,
            'comment': comment,
        })
    form.save()
    return redirect('blog:post_detail', post_id=comment.post_id)


@login_required
def delete_comment(request, post_id, comment_id):
    """Удаление комментария его автором или администратором."""
    comment = get_object_or_404(
        Comment,
        id=comment_id,
        post_id=post_id,
    )
    if comment.author != request.user and not request.user.is_staff:
        return redirect('blog:post_detail', post_id=comment.post_id)
    if request.method == 'POST':
        comment.delete()
        return redirect('blog:post_detail', post_id=comment.post_id)
    return render(request, 'blog/comment.html', {'comment': comment})


@login_required
def edit_profile(request):
    """Редактирование собственного профиля."""
    form = UserEditForm(request.POST or None, instance=request.user)
    if not form.is_valid():
        return render(request, 'blog/user.html', {'form': form})
    form.save()
    return redirect('blog:profile', username=request.user.username)


class RegistrationView(CreateView):
    """Регистрация нового пользователя."""

    form_class = RegistrationForm
    template_name = 'registration/registration_form.html'
    success_url = reverse_lazy('login')
