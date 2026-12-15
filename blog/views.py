from django.shortcuts import render


def index(request):
    context = {
        "blog_title": "Мой учебный Django-блог",
        "description": "Учебный блог о Python, Django и первых веб-проектах.",
        "posts_count": 6,
        "author": {
            "name": "Арсений Халявин",  
            "role": "Студент курса Python",
        },
        "tags": ["Django", "Python", "SQLite", "Git"],
    }
    return render(request, "blog/index.html", context)


def about(request):
    context = {
        "project_name": "django_blog",
        "author_name": "Арсений Халявин",
        "tech_stack": {
            "backend": "Python + Django",
            "config": "django-environ + .env",
            "vcs": "Git и GitHub",
        },
        "goals": [
            "Разобраться с маршрутами и шаблонами Django",
            "Научиться читать настройки из .env",
            "Освоить работу с Git-коммитами",
        ],
    }
    return render(request, "blog/about.html", context)