# Taski

Учебный список задач на Django и React. Nginx раздаёт фронтенд и статику
админки и передаёт запросы к API в Gunicorn. Данные хранятся в PostgreSQL.

## Локальный запуск

Скопируйте `.env.example` в `.env` и задайте случайные значения для
`POSTGRES_PASSWORD` и `DJANGO_SECRET_KEY`.

```bash
docker compose up --build --wait
docker compose exec backend python manage.py test
docker compose run --rm --no-deps -e CI=true frontend npm test -- --watchAll=false --runInBand
docker compose stop
```

Сайт открывается на `http://localhost:8000/`, админка —
на `http://localhost:8000/admin/`. Для входа в админку выполните
`docker compose exec backend python manage.py createsuperuser`.

## GitHub Actions

Пуш в `main` запускает Ruff, тесты Django на PostgreSQL и тесты React.
После успешных проверок публикуются образы `taski_backend`,
`taski_frontend` и `taski_gateway` с тегами `latest` и SHA коммита.

Для публикации задайте переменную `DOCKERHUB_USERNAME` и секрет
`DOCKERHUB_TOKEN` с правом записи. Для уведомлений задайте секреты
`TELEGRAM_BOT_TOKEN` и `TELEGRAM_CHAT_ID`.
Линтер и тесты работают и до настройки этих параметров.

## Сервер

Подготовьте `~/taski` на том же сервере, где работает Kittygram. Сохраните
там `docker-compose.production.yml` и отдельный `.env` с именем Docker Hub,
ключом и паролем базы. Укажите домен Taski в `DJANGO_ALLOWED_HOSTS`, оставьте
порт 8000 и направьте запросы с внешнего Nginx на `127.0.0.1:8000`. Шаблон
для двух доменов находится в `deploy/nginx/sprint.conf.example` в Kittygram.

```bash
docker compose -f docker-compose.production.yml pull
docker compose -f docker-compose.production.yml up -d --wait
```

Чтобы включить обновление через GitHub Actions, задайте
`TASKI_DEPLOY_ENABLED=true`, переменные `SSH_HOST` и `SSH_USER`, а также
секреты `SSH_KEY` и `SSH_KNOWN_HOSTS`. Workflow обновляет только каталог
`~/taski` и использует образы с тегом SHA проверенного коммита.
