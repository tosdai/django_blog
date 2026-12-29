from django.shortcuts import render
from django.http import Http404
from django.core.paginator import Paginator

from .data import CATEGORIES, POSTS


def index(request):
    context = {
        "title": "Мой Django-блог",
        "blog_description": "Учебный блог на Django: лента публикаций, статика и шаблоны.",
        "posts_count": len([p for p in POSTS if p["is_published"]]),
        "author": {
            "name": "Арсений Халявин",
            "role": "Студент курса Python",
        },
        "tags": ["Django", "Python", "Шаблоны"],
    }
    return render(request, "blog/index.html", context)


def post_list(request):
    q = request.GET.get("q", "").strip()
    cat = request.GET.get("cat", "").strip()

    posts = [post for post in POSTS if post["is_published"]]

    if cat:
        posts = [post for post in posts if post["category"]["slug"] == cat]

    if q:
        q_lower = q.lower()
        posts = [
            post for post in posts
            if q_lower in post["title"].lower()
            or q_lower in post["description"].lower()
        ]

    paginator = Paginator(posts, 5)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "title": "Публикации блога",
        "categories": CATEGORIES,
        "page_obj": page_obj,
        "q": q,
        "cat": cat,
        "total_count": len(posts),
    }
    return render(request, "blog/post_list.html", context)


def post_detail(request, post_slug):
    post = None
    for item in POSTS:
        if item["is_published"] and item["slug"] == post_slug:
            post = item
            break

    if post is None:
        raise Http404("Публикация не найдена")

    return render(request, "blog/post_detail.html", {"post": post})


def about(request):
    context = {
        "title": "О проекте",
        "project_title": "Django-блог",
        "author_name": "Арсений Халявин",
        "status": "beta",
        "technologies": [
            {"name": "Django", "purpose": "веб-фреймворк"},
            {"name": "django-environ", "purpose": "настройки из .env"},
        ],
    }
    return render(request, "blog/about.html", context)