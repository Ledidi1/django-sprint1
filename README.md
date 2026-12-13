# Блогикум

Учебный проект курса «Python-разработчик» Яндекс Практикума.
Первая часть: Django-проект без базы данных — публикации хранятся
в списке словарей, страницы собираются из шаблонов, подключена статика.

## Стек

- Python 3.12
- Django 3.2.16
- pytest + pytest-django
- flake8

## Структура проекта

```
.
├── blogicum/
│   ├── blog/            # публикации: представления и маршруты
│   ├── pages/           # статические страницы «О проекте» и «Правила»
│   ├── blogicum/        # настройки и главный urls.py
│   ├── templates/       # base.html, blog/, pages/, includes/
│   ├── static/          # css/style.css, img/logo.png, img/fav/
│   └── manage.py
├── tests/               # тесты проекта
├── .flake8
├── pytest.ini
├── requirements.txt
└── README.md
```

## Запуск

```bash
py -3.12 -m venv venv
source venv/Scripts/activate        # Windows (Git Bash)
# source venv/bin/activate          # macOS / Linux

python -m pip install -r requirements.txt

cd blogicum
python manage.py migrate
python manage.py runserver
```

Сайт будет доступен по адресу <http://127.0.0.1:8000/>.

## Страницы проекта

| Адрес | Представление | Шаблон |
| --- | --- | --- |
| `/` | `blog.views.index` | `blog/index.html` |
| `/posts/<int:id>/` | `blog.views.post_detail` | `blog/detail.html` |
| `/category/<slug:category_slug>/` | `blog.views.category_posts` | `blog/category.html` |
| `/pages/about/` | `pages.views.about` | `pages/about.html` |
| `/pages/rules/` | `pages.views.rules` | `pages/rules.html` |

## Как устроено

- Публикации лежат в списке `posts` в модуле `blog/views.py`.
- Главная страница передаёт в шаблон `posts[::-1]` — от последней
  публикации к первой.
- `post_detail` сравнивает `id` из URL с ключом `'id'` каждого словаря,
  а не использует его как индекс списка; если поста нет — отдаёт 404.
- Страница категории выводит `category_slug` из URL, список постов
  появится во второй части проекта.
- Маршруты приложений подключаются только через `include`
  с пространствами имён `blog` и `pages`.
- Шаблоны и статика расположены на уровне проекта
  (`blogicum/templates/`, `blogicum/static/`).

## Тесты

Из корня репозитория (виртуальное окружение активировано):

```bash
pytest
flake8 blogicum tests
```

## Лицензия

MIT — см. [LICENSE](LICENSE).
