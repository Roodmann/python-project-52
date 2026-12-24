.PHONY: install build-css collectstatic migrate build render-start

build:
	./build.sh

render-start:
	gunicorn task_manager.wsgi

install:
	uv sync

build-css:
	uv run python manage.py tailwind build --force

collectstatic:
	uv run python manage.py collectstatic --noinput

migrate:
	uv run python manage.py migrate

