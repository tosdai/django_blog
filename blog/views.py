from django.shortcuts import render
from .data import CATEGORIES, POSTS


def index(request):
    context = {
        "title": "Мой Django-блог",
        "blog_description": "Учебный блог на Django: лента публикаций, статика и шаблоны.",
        "posts_count": len([p for p in POSTS if p["is_published"]]),
        "author": {
            "name": "Арсений Халвин",
            "role": "Студент курса Python",
        },
        "tags": ["Django", "Python", "Шаблоны"],
    }
    return render(request, "blog/index.html", context)


def post_list(request):
    published_posts = [post for post in POSTS if post["is_published"]]
    context = {
        "title": "Публикации блога",
        "categories": CATEGORIES,
        "posts": published_posts,
    }
    return render(request, "blog/post_list.html", context)


def about(request):
    context = {
        "title": "О проекте",
        "project_title": "Django-блог",
        "author_name": "Арсений Халвин",
        "status": "beta",
        "technologies": [
            {"name": "Django", "purpose": "веб-фреймворк"},
            {"name": "django-environ", "purpose": "настройки из .env"},
        ],
    }
    return render(request, "blog/about.html", context)