# Интернет-магазин на Django REST API

REST API интернет-магазина на Django REST Framework. Проект реализует регистрацию и JWT-авторизацию, профиль и баланс пользователя, каталог товаров, корзину и оформление заказа с проверкой остатков и баланса в рамках транзакции.

## Что умеет проект

- Регистрация пользователей
- Авторизация по JWT
- Просмотр и редактирование профиля
- Пополнение баланса
- Просмотр списка товаров для всех пользователей
- Создание, редактирование и удаление товаров только администратором
- Работа с корзиной: добавление товара, изменение количества, удаление, просмотр
- Создание заказа из корзины
- Проверка остатков на складе при оформлении заказа
- Проверка и списание баланса при оформлении заказа
- Списание товаров со склада
- Очистка корзины после успешного заказа
- Логирование успешных заказов в консоль и файл `orders.log`
- Swagger-документация и OpenAPI schema через `drf-spectacular`
- Запуск через Docker и Docker Compose
- Базовые API-тесты

## Стек

- Python 3.11+
- Django 4.2
- Django REST Framework
- PostgreSQL
- Simple JWT
- drf-spectacular
- Docker / Docker Compose

## Структура проекта

```text
apps/
  users/      Пользователи, авторизация, профиль, баланс
  products/   Каталог товаров
  cart/       Корзина
  orders/     Заказы и бизнес-логика оформления
config/       Настройки Django и маршруты
tests/        API-тесты
```

## API endpoints

- `POST /api/auth/register/` - регистрация
- `POST /api/auth/login/` - получение JWT токенов
- `POST /api/auth/refresh/` - обновление access token
- `GET/PATCH /api/auth/profile/` - профиль пользователя
- `POST /api/auth/deposit/` - пополнение баланса
- `GET /api/products/` - список товаров
- `POST /api/products/` - создать товар
- `GET/PATCH/DELETE /api/products/{id}/` - работа с товаром
- `GET /api/cart/` - получить корзину
- `POST /api/cart/items/` - добавить товар в корзину
- `PATCH /api/cart/items/{id}/` - изменить количество товара в корзине
- `DELETE /api/cart/items/{id}/` - удалить товар из корзины
- `GET /api/orders/` - список заказов пользователя
- `POST /api/orders/create/` - оформить заказ из корзины

Документация API:

- `GET /api/schema/`
- `GET /api/docs/`

## Запуск через Docker Compose

Перед запуском убедись, что Docker Desktop или другой Docker daemon запущен.

Команда для старта проекта:

```bash
docker compose up --build
```

После запуска приложение будет доступно по адресам:

- `http://localhost:8000/`
- `http://localhost:8000/api/docs/`
- `http://localhost:8000/admin/`

## Локальный запуск без Docker

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Linux / macOS

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Если переменные PostgreSQL не заданы, локально проект использует SQLite.

## Переменные окружения

В репозитории есть файл `.env` со следующими переменными:

```env
DEBUG=True
SECRET_KEY=change-me
ALLOWED_HOSTS=localhost,127.0.0.1
POSTGRES_DB=shop
POSTGRES_USER=shop
POSTGRES_PASSWORD=shop
POSTGRES_HOST=db
POSTGRES_PORT=5432
```

## Тесты

Запуск тестов:

```bash
python manage.py test
```

## Особенности бизнес-логики

- Только администратор может создавать, изменять и удалять товары.
- Оформление заказа выполняется внутри транзакции.
- Перед созданием заказа проверяются остатки товаров.
- Перед созданием заказа проверяется баланс пользователя.
- Баланс списывается только при успешном оформлении заказа.
- Остатки на складе уменьшаются только при успешном оформлении заказа.
- После успешного заказа корзина очищается.
- Успешные заказы логируются в консоль и файл `orders.log`.
