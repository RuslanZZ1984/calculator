# Expense Calculator

Приложение для разделения расходов между участниками события.

## Stack
- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Alembic
- Docker (опционально)

## Быстрый старт с Docker

docker compose down -v          # снести всё, включая БД
docker compose up -d            # поднять с нуля
docker compose logs -f app      # смотреть, как entrypoint накатывает миграции

docker compose up -d --force-recreate app
1. Скопируйте настройки: `cp .env.example .env`
2. Запустите: `docker compose up -d`

с логами: docker compose logs -f app

С билдом docker compose up -d --build
3. Примените миграции: `docker exec -it calculator-app-1 alembic upgrade head`
4. Откройте: http://localhost:8005/docs


логи:
docker compose logs -f app


Остановка: `docker compose down`

## Локальный запуск (без Docker)

Устанавливаем Python 3.12 и запускаем виртуальное окружение
Создаем виртуальное окружение:
py -3.12 -m venv venv
alembic upgrade head

Запускаем его:
venv\scripts\activate

Проверяем при запуске (python --version), должно быть
Python 3.12.x

Для линукс - устанавливаем venv
sudo apt install python3.12-venv -y

создаём виртуальное окружение
python3 -m venv venv

активируем
source venv/bin/activate

Устанавливаем библиотеки:
pip install -r requirements.txt

Инициируем Алембик:
alembic init alembic

Дальше применяем:
alembic revision --autogenerate -m "initial"
alembic upgrade head

По директориям:
crud - тут работа с БД
schemas - тут схемы проверки вводных данных через pydantic
services -  тут уже логика обработки

По основным таблицам - логика:
User
  ↓
Event (owner_id)
  ↓
EventMember (user внутри события)
  ↓
Expense (кто заплатил)
  ↓
ExpenseSplit (как делим)

запустить тест для проверки заполнения
python -m scripts.test_db 

Запускаем Uvicorn:
uvicorn app.main:app --reload --port 8005

Проверяем:
http://127.0.0.1:8000/docs

SELECT * FROM public.users;
SELECT * FROM public.events;
SELECT * FROM public.expenses;
SELECT * FROM public.event_members;
SELECT * FROM public.expense_splits;

Delete from public.expense_splits;
Delete from public.expenses;
Delete from public.event_members;
Delete from public.events;
Delete from public.users;
Delete from public.users;

