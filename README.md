# Weather Data Analyzer (FastAPI + Celery + Redis + PostgreSQL)

Розподілена система для аналізу погодних даних по місту з використанням фонових задач через Celery.

---

## Можливості

- FastAPI REST API
- Асинхронна обробка задач через Celery
- Redis як брокер повідомлень
- PostgreSQL для збереження результатів
- Інтеграція із зовнішнім API (Open-Meteo)
- Погодна аналітика:
  - середня максимальна температура за 30 днів
  - найспекотніший день
  - найхолодніший день
- Система відстеження статусу задач (processing / completed / failed)

---

## Архітектура
```http
Клієнт → FastAPI → Celery → Redis → Worker → Open-Meteo API → PostgreSQL → FastAPI
```
---

## Технології

- Python 3.12.8
- FastAPI
- Celery
- Redis
- PostgreSQL
- SQLAlchemy
- HTTPX
- Docker/Docker Compose

---

## 📦 API Endpoints

### Створити задачу аналізу

```http
POST /weather/analyze
```
Запит:
```http
{
  "city": "Kyiv"
}
```
Відповідь:
```http
{
  "status": "Task created",
  "task_id": "abc123-hjhjk2-231hkd"
}
```
Отримати результат задачі
```http
GET /weather/result/{task_id}
```
Статус: в обробці
```http
{
  "status": "processing",
  "message": "Task is still running"
}
```
Статус: завершено
```http
{
  "status": "completed",
  "data": {
    "city": "Kyiv",
    "average_max_temp": 12.1,
    "hottest_day": {
      "date": "2026-03-27",
      "temp": 17.3
    },
    "coldest_day": {
      "date": "2026-03-17",
      "temp": -0.4
    }
  }
}
```

---

Як це працює
1. Користувач надсилає назву міста
2. FastAPI створює Celery задачу
3. Celery worker:
   - отримує координати міста (geocoding API)
   - завантажує погодні дані (30 днів)
   - обчислює:
      - середню максимальну температуру
      - найгарячіший день
      - найхолодніший день
   - зберігає результат у PostgreSQL
4. FastAPI повертає результат через endpoint

---

Запуск проєкту
```http
docker-compose up --build
```