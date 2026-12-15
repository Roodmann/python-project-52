build:
	./build.sh
setup:
	install collectstatic migrate
render-start:
	gunicorn task_manager.wsgi
install:
	uv sync
collectstatic:
	uv run python manage.py collectstatic
migrate:
	uv run python manage.py migrate


