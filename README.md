# Контрольная работа №3

В репозитории собраны отдельные FastAPI-приложения для заданий `6.1`-`6.5`. Задания разнесены по папкам, потому что в нескольких пунктах используются одинаковые маршруты, но разная логика аутентификации.

## Установка

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Запуск

### Задание 6.1

```bash
uvicorn task_6_1.main:app --reload
```

Проверка:

```bash
curl -i http://localhost:8000/login
curl -i -u wrong:wrong http://localhost:8000/login
curl -i -u admin:secret123 http://localhost:8000/login
```

### Задание 6.2

```bash
uvicorn task_6_2.main:app --reload
```

Проверка:

```bash
curl -X POST -H "Content-Type: application/json" \
  -d '{"username":"user1","password":"correctpass"}' \
  http://localhost:8000/register

curl -u user1:correctpass http://localhost:8000/login
curl -i -u user1:wrongpass http://localhost:8000/login
```

### Задание 6.3

Сначала скопировать `.env.example` в `.env` и при необходимости поменять значения.

```bash
uvicorn task_6_3.main:app --reload
```

Проверка:

```bash
curl -i http://localhost:8000/docs
curl -i -u docsadmin:docssecret http://localhost:8000/docs
curl -i http://localhost:8000/openapi.json
```

Для PROD:

```bash
MODE=PROD uvicorn task_6_3.main:app --reload
curl -i http://localhost:8000/docs
```

### Задание 6.4

```bash
uvicorn task_6_4.main:app --reload
```

Проверка:

```bash
curl -X POST -H "Content-Type: application/json" \
  -d '{"username":"john_doe","password":"securepassword123"}' \
  http://localhost:8000/login
```

Токен из ответа подставить в запрос:

```bash
curl -H "Authorization: Bearer <token>" http://localhost:8000/protected_resource
```

### Задание 6.5

```bash
uvicorn task_6_5.main:app --reload
```

Проверка:

```bash
curl -X POST -H "Content-Type: application/json" \
  -d '{"username":"alice","password":"qwerty123"}' \
  http://localhost:8000/register

curl -X POST -H "Content-Type: application/json" \
  -d '{"username":"alice","password":"qwerty123"}' \
  http://localhost:8000/login
```

Токен из ответа подставить в запрос:

```bash
curl -H "Authorization: Bearer <token>" http://localhost:8000/protected_resource
```

## Структура

- `task_6_1/` - базовая HTTP Basic аутентификация для `/login`
- `task_6_2/` - регистрация, хэширование паролей и повторное использование зависимости аутентификации
- `task_6_3/` - защита `/docs` и `/openapi.json` в `DEV`, скрытие документации в `PROD`
- `task_6_4/` - JWT-аутентификация
- `task_6_5/` - JWT + регистрация + rate limiting

