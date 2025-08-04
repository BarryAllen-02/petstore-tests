# Petstore API Autotests

Пример автотестов для публичного сервиса Swagger Petstore: https://petstore.swagger.io

## Стек технологий

- Python 3
- Pytest
- Requests

## Установка и запуск

1. Клонируйте репозиторий:
   ```
   git clone https://github.com/BarryAllen-02/petstore-tests.git
   cd petstore-tests
   ```

2. Установите зависимости:
   ```
   pip install -r requirements.txt
   ```

3. Запустите тесты:
   ```
   pytest
   ```

## Структура проекта

- `utils/api_client.py` — API-клиент для работы с методами pet, store и user
- `utils/helpers.py` — вспомогательные функции (ожидание создания/удаления сущностей, генерация данных и др.)
- `tests/test_pet.py` — тесты для работы с питомцами
- `tests/test_store.py` — тесты для заказов
- `tests/test_user.py` — тесты для пользователей

## Покрытие тестами

### Pet
- **POST /pet** — добавление питомца  
- **GET /pet/{petId}** — получение питомца  
- **PUT /pet** — обновление питомца  
- **POST /pet/{petId}** (form) — обновление через форму  
- **DELETE /pet/{petId}** — удаление питомца  
- **GET /pet/findByStatus** — поиск по статусу

### Store
- **POST /store/order** — оформление заказа  
- **GET /store/order/{orderId}** — получение заказа

### User
- **POST /user** — создание пользователя  
- **GET /user/{username}** — получение пользователя  
- **GET /user/login** — логин пользователя

## Примечания

- Для надёжности реализована логика повторных запросов (retry), так как API может быть нестабильным.
- Проект легко расширяется: можно добавлять новые тесты и модули по мере необходимости.