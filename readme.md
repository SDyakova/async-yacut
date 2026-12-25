# YaCut

Сервис укорачивания ссылок: превращает длинные URL в короткие,
а также загружает несколько файлов на Яндекс Диск и выдаёт
короткие ссылки на их скачивание.

## Возможности

- создание короткой ссылки с автоматически сгенерированным
  идентификатором (6 случайных символов) или с пользовательским
  вариантом длиной до 16 символов;
- переадресация по короткой ссылке на исходный адрес;
- загрузка нескольких файлов на Яндекс Диск и получение коротких
  ссылок для их скачивания;
- веб-интерфейс: главная страница `/` и страница загрузки файлов `/files`;
- REST API: `POST /api/id/` — создать короткую ссылку,
  `GET /api/id/<short_id>/` — получить оригинальную ссылку
  (спецификация — в файле `openapi.yml`).

## Стек технологий

- Python 3.10
- Flask 3, Flask-SQLAlchemy, Flask-Migrate, Flask-WTF
- SQLite
- aiohttp и asyncio — асинхронные запросы к API Яндекс Диска
- pytest, flake8

## Запуск проекта

1. Клонировать репозиторий и перейти в него:

   ```bash
   git clone git@github.com:SDyakova/async-yacut.git
   cd async-yacut
   ```

2. Создать и активировать виртуальное окружение:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

   Для Windows: `source venv/Scripts/activate`.

3. Установить зависимости:

   ```bash
   python3 -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Создать в корне проекта файл `.env` (пример — `.env.example`):

   ```env
   FLASK_APP=yacut
   SECRET_KEY=your_secret_key
   DATABASE_URI=sqlite:///db.sqlite3
   DISK_TOKEN=your_yandex_disk_oauth_token
   ```

   | Переменная | Назначение |
   | --- | --- |
   | `FLASK_APP` | приложение для Flask CLI |
   | `SECRET_KEY` | ключ для подписи сессий и CSRF-токенов |
   | `DATABASE_URI` | строка подключения к БД (ключ `SQLALCHEMY_DATABASE_URI`) |
   | `DISK_TOKEN` | OAuth-токен Яндекс Диска с правами `cloud_api:disk.app_folder` и `cloud_api:disk.info` |

   `DISK_TOKEN` нужен для загрузки файлов на странице `/files`:
   без него файлы на Диск не загрузятся.

5. Применить миграции:

   ```bash
   flask db upgrade
   ```

6. Запустить проект:

   ```bash
   flask run
   ```

После запуска доступны:

- главная страница — http://127.0.0.1:5000/
- загрузка файлов — http://127.0.0.1:5000/files
- API — http://127.0.0.1:5000/api/id/

## Тесты и линтер

```bash
pytest
flake8
```

## Автор

[SDyakova](https://github.com/Sdyakova)
