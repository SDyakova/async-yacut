### Как запустить проект Yacut:

Клонировать репозиторий и перейти в него в командной строке:

```
git clone git@github.com:SDyakova/async-yacut.git
```

```
cd async-yacut
```

Cоздать и активировать виртуальное окружение:

```
python3 -m venv venv
```

* Если у вас Linux/macOS

    ```
    source venv/bin/activate
    ```

* Если у вас windows

    ```
    source venv/Scripts/activate
    ```

Установить зависимости из файла requirements.txt:

```
python3 -m pip install --upgrade pip
```

```
pip install -r requirements.txt
```

Создать в директории проекта файл `.env` с переменными окружения
(пример — в файле `.env.example`):

```
FLASK_APP=yacut
SECRET_KEY=your_secret_key
DATABASE_URI=sqlite:///db.sqlite3
DISK_TOKEN=your_yandex_disk_oauth_token
```

`DISK_TOKEN` — OAuth-токен приложения Яндекс Диска с правами
`cloud_api:disk.app_folder` и `cloud_api:disk.info`. Без него не работает
загрузка файлов на странице `/files`.

Создать базу данных и применить миграции:

```
flask db upgrade
```

Запустить проект:

```
flask run
```

После запуска доступны:

- главная страница — http://127.0.0.1:5000/
- загрузка файлов — http://127.0.0.1:5000/files
- API — `POST /api/id/` и `GET /api/id/<short_id>/` (см. `openapi.yml`)
