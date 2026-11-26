# django-portfolio-cms

Personal portfolio CMS with Django admin and public project listing.

[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.1-092e20.svg)](https://www.djangoproject.com/)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![mypy strict](https://img.shields.io/badge/mypy-strict-blue.svg)](http://mypy.readthedocs.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Features

- Project model with title, description, category, tech stack, GitHub/demo links, image
- Category model for grouping projects
- Featured projects flag for highlighting on the home page
- Public project listing page with category filtering
- Project detail page
- Django admin for managing projects and categories
- SQLite by default, easy to switch to PostgreSQL/MySQL via `DATABASE_URL`

## Quickstart

```bash
# Clone
git clone https://github.com/dblzroch/django-portfolio-cms.git
cd django-portfolio-cms

# Install deps
uv sync --dev

# Copy env example
cp .env.example .env
# Edit .env with your own SECRET_KEY

# Run migrations
uv run python manage.py migrate

# Create superuser
uv run python manage.py createsuperuser

# Start server
uv run python manage.py runserver

# Run tests
uv run pytest
```

## Tech Stack

- **Framework:** Django 5.1
- **Database:** SQLite (dev), configurable via `DATABASE_URL`
- **Testing:** pytest, pytest-django, coverage
- **Lint/Format:** ruff
- **Types:** mypy strict

## Project Standards

- Python 3.12+
- `uv` with `[dependency-groups]` (PEP 735)
- `ruff check` + `ruff format`
- `mypy strict`
- `pytest` with coverage ≥ 80%
- CI on GitHub Actions
- `.env.example` committed, never `.env`
- Conventional Commits
- README in English
- MIT License, 2026, Diego (dblzroch)

## License

MIT License — see [LICENSE](LICENSE).
