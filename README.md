# Django Project Setup

## Create Virtual Environment

```bash
# macOS & Linux
python3 -m venv env
# Windows
python -m venv env
```

## Activate Virtual Environment

```bash
# macOS & Linux
source env/bin/activate
# Windows
.\env\Scripts\activate
```

## Dependency Management

### Freeze dependencies

```bash
pip freeze > requirements.txt
```

### Install dependencies

```bash
pip install -r requirements.txt
```

## Start a [new Django project](https://docs.djangoproject.com/en/5.2/ref/django-admin/#startproject)

```bash
django-admin startproject firstdjango
```

## Run project

```bash
python manage.py runserver
```

## Migrations

```
python manage.py makemigrations
python manage.py migrate
```

# [Django REST framework](https://www.django-rest-framework.org)
