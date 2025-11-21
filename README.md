# Raspberry Pi Shop Backend

Backend-приложение для интернет-магазина Raspberry Pi, разработанное на Django с использованием Django Ninja для создания REST API.

## Описание проекта

Это полноценное backend-решение для интернет-магазина, которое включает в себя управление товарами, категориями, корзиной покупок, заказами и доставкой. Проект спроектирован с учетом современных практик разработки и готов к развертыванию в production-среде.

## Функциональность

- **Управление товарами**: добавление, редактирование и управление продуктами с описаниями в формате Markdown
- **Категоризация товаров**: иерархическая система категорий с автоматической генерацией slug
- **Корзина покупок**: функционал для управления товарами в корзине
- **Обработка заказов**: полный жизненный цикл заказа с отслеживанием статусов
- **Управление доставкой**: информация о доставке с поддержкой юридических и физических лиц
- **Интеграция с платежной системой**: интеграция с Forte Bank для обработки платежей
- **Административная панель**: полноценная админ-панель Django для управления контентом

## Технологический стек

- **Backend**: Django 5.1
- **API**: Django Ninja 1.3.0
- **База данных**: SQLite (в разработке), легко настраивается под PostgreSQL или MySQL
- **Аутентификация**: встроенная система аутентификации Django
- **Markdown**: django-markdownfield для форматирования описаний товаров
- **CORS**: django-cors-headers для поддержки кросс-доменных запросов
- **Статические файлы**: WhiteNoise для обслуживания статических файлов
- **Веб-сервер**: Gunicorn
- **Контейнеризация**: Docker и Docker Compose

## Структура проекта

```
raspberrypi_shop_back/
├── carts/                 # Приложение для управления корзиной
├── categories/            # Приложение для управления категориями
├── deliveries/            # Приложение для управления доставкой
├── orders/                # Приложение для управления заказами
├── products/              # Приложение для управления товарами
├── raspberrypi_shop_backend/  # Основные настройки проекта
├── static/                # Статические файлы
├── staticfiles/           # Собранные статические файлы
├── docker-compose.yml     # Конфигурация Docker Compose
├── Dockerfile             # Конфигурация Docker
├── manage.py              # Скрипт управления Django
└── requirements.txt       # Зависимости Python
```

## API Эндпоинты

### Товары
- `GET /api/products/` - Получение списка всех товаров
- `GET /api/products/{product_id}` - Получение информации о конкретном товаре
- `GET /api/products/by_category/{category_id}` - Получение товаров по категории

### Категории
- `GET /api/categories/` - Получение списка всех категорий
- `GET /api/categories/{category_id}` - Получение информации о конкретной категории
- `GET /api/categories/by_slug/{slug}` - Получение категории по slug

### Корзина
- `POST /api/carts/` - Создание новой записи в корзине (требуется авторизация)

### Заказы
- `POST /api/orders/` - Создание нового заказа (требуется авторизация)
- `POST /api/orders/payment_status` - Обновление статуса оплаты заказа

### Доставка
- `POST /api/deliveries/` - Создание информации о доставке (требуется авторизация)

## Интеграция с платежной системой Forte Bank

Проект интегрирован с платежной системой Forte Bank для обработки онлайн-платежей. Интеграция включает:

- Обработку уведомлений о статусе платежа
- Автоматическое обновление статуса заказа после успешной оплаты
- Безопасную обработку платежных данных

Для настройки интеграции с Forte Bank необходимо:

1. Получить учетные данные в банке
2. Настроить IP-адреса в файле `raspberrypi_shop_backend/utils.py`
3. Настроить обработчики вебхуков для приема уведомлений о статусе платежа

## Установка и настройка

### Требования

- Python 3.12+
- Docker и Docker Compose (рекомендуется)
- Git

### Установка с помощью Docker (рекомендуется)

1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com/your-username/raspberry-pi-shop-back.git
   cd raspberry-pi-shop-back
   ```

2. Создайте файл `.env` в корне проекта с следующими переменными:
   ```env
   DJANGO_SECRET_KEY=your-secret-key-here
   DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1,your-domain.com
   DJANGO_SUPERUSER_USERNAME=admin
   DJANGO_SUPERUSER_PASSWORD=your-admin-password
   DJANGO_SUPERUSER_EMAIL=admin@example.com
   DJANGO_CSRF_COOKIE_DOMAIN=localhost
   DJANGO_CSRF_TRUSTED_ORIGINS=http://localhost,https://your-domain.com
   ```

3. Запустите проект с помощью Docker Compose:
   ```bash
   docker-compose up --build
   ```

4. Проект будет доступен по адресу: `http://localhost:8003`

### Установка без Docker

1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com/your-username/raspberry-pi-shop-back.git
   cd raspberry-pi-shop-back
   ```

2. Создайте виртуальное окружение:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Для Windows: venv\Scripts\activate
   ```

3. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

4. Выполните миграции базы данных:
   ```bash
   python manage.py migrate
   ```

5. Создайте суперпользователя:
   ```bash
   python manage.py createsuperuser
   ```

6. Соберите статические файлы:
   ```bash
   python manage.py collectstatic
   ```

7. Запустите сервер разработки:
   ```bash
   python manage.py runserver
   ```

8. Проект будет доступен по адресу: `http://localhost:8000`

## Настройка для production

Для развертывания в production-среде:

1. Установите переменные окружения:
   ```env
   DEBUG=False
   ALLOWED_HOSTS=your-domain.com
   SECRET_KEY=your-production-secret-key
   ```

2. Настройте базу данных PostgreSQL или MySQL в `settings.py`

3. Настройте веб-сервер (Nginx + Gunicorn)

4. Настройте SSL-сертификаты

5. Настройте резервное копирование базы данных

## Фронтенд

Фронтенд часть проекта находится в отдельном репозитории https://github.com/robotickz/raspberrypikz-frontend.

## Лицензия

Этот проект под лицензией MIT.
