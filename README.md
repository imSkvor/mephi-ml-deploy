# Сервис прогнозирования дефолта по кредитным картам

## Обзор
ML-сервис для прогнозирования дефолта по кредитным картам с контейнеризацией и поддержкой A/B-тестирования.

## Структура проекта

```
credit-card-ml-deployment/
├── app/
│   ├── __init__.py
│   ├── api.py              # Flask-приложение
│   └── model_handler.py    # Загрузка и использование модели
├── models/
│   ├── train_model.py      # Скрипт обучения модели
│   └── model_v1.pkl        # Сохраненная модель
├── tests/
│   └── test_api.py         # Тесты API
├── docker/
│   └── Dockerfile          # Конфигурация Docker
├── requirements.txt        # Зависимости Python
├── docker-compose.yml      # Опционально: для оркестрации
├── ab_test_plan.md         # Документация по A/B-тесту
└── README.md               # Основная документация
```

## Быстрый старт

### Локальный запуск

1. Создайте виртуальное окружение:
```bash
    uv venv
```

2. Активируйте:
    - Linux/Mac:
```bash
    source venv/bin/activate
```

3. Установите зависимости:
```bash
    uv pip install -r requirements.txt
```

Альтернативно:
```bash
    python -m venv venv
    source venv/bin/activate
    uv pip install -r requirements.txt
```

4. Обучите модель:
```bash
    python models/train_model.py
```

5. Запустите API:
```bash
    python app/api.py
```

### Запуск в Docker

1. Соберите образ:
```bash
    docker build -t credit-ml-api .
```

2. Запустите контейнер:
```bash
    docker run -p 5000:5000 credit-ml-api
```

## Эндпоинты API

### POST /predict

Пример запроса:
```bash
    curl -X POST http://localhost:5000/predict   -H "Content-Type: application/json"   -d '{
        "LIMIT_BAL": 20000,
        "SEX": 1,
        "EDUCATION": 2,
        "MARRIAGE": 1,
        "AGE": 25,
        "PAY_0": -1,
        "PAY_2": -1,
        "PAY_3": -1,
        "PAY_4": -1,
        "PAY_5": -1,
        "PAY_6": -1,
        "BILL_AMT1": 0,
        "BILL_AMT2": 0,
        "BILL_AMT3": 0,
        "BILL_AMT4": 0,
        "BILL_AMT5": 0,
        "BILL_AMT6": 0,
        "PAY_AMT1": 0,
        "PAY_AMT2": 0,
        "PAY_AMT3": 0,
        "PAY_AMT4": 0,
        "PAY_AMT5": 0,
        "PAY_AMT6": 0
    }'
```
Пример ответа:
```bash
    {
        "model_version":"v1",
        "prediction":0,
        "probability":0.14223364058359728
    }
```

### GET /health

Пример запроса:
```bash
    curl http://localhost:5000/health
```

Пример ответа:
```bash
    {
        "status": "healthy"
    }
```

## Архитектурные решения

### Монолит vs Микросервисы

В данном проекте выбрана монолитная архитектура, так как:
- Единая ответственность: кредитный скоринг
- Низкая операционная сложность
- Простота развертывания и поддержки
- Достаточно для ожидаемой нагрузки

**Когда рассматривать микросервисы:**
- Несколько независимых ML-моделей
- Разные требования к масштабированию
- Потребность в автономности команд

### Production-развертывание

Для промышленной среды рекомендуется использовать:
- `Gunicorn` в качестве `WSGI`-сервера
- `NGINX` в качестве обратного прокси
- `Docker Compose` для оркестрации

### Брокер сообщений (Концепт)

Для асинхронной обработки можно интегрировать `RabbitMQ`:
- Пакетные предсказания
- Логирование и мониторинг
- Триггеры для переобучения моделей

### Мониторинг

- Логирование запросов/ответов в формате JSON
- ELK-стек для агрегации логов
- Prometheus + Grafana для метрик

### MLOps инструменты

- `DVC`: контроль версий для датасетов и моделей
- `MLflow`: отслеживание экспериментов и реестр моделей

## Бизнес-метрики

1. Снижение ожидаемых потерь: сумма (probability * credit_limit) для одобренных клиентов
2. Коэффициент одобрения: процент одобренных заявок при фиксированном уровне риска

## Тестирование

Запуск тестов:
```bash
    pytest tests/ -v
```

## Docker Hub

У меня решительно не загрузился...
Но совершенно корректно работает как выше:
```bash
    docker build -t credit-ml-api .
    docker run -p 5000:5000 credit-ml-api
```
