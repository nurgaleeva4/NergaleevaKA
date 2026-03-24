# Лабораторная работа №4
## Работа с базами данных – SQLAlchemy и Alembic

**Студент:** Нургалеева К.А.  
**Группа:** МОА-231

---

## Выполненные задания

### №1 Подготовительный этап
<img width="974" height="98" alt="image" src="https://github.com/user-attachments/assets/575ef467-8b5f-43bf-a1f3-154d6b8d9795" />

- Создан проект с использованием `uv`
  <img width="974" height="215" alt="image" src="https://github.com/user-attachments/assets/ec2baa96-b923-466e-9416-7dc8ceebf315" />
<img width="974" height="346" alt="image" src="https://github.com/user-attachments/assets/b68819f7-e315-483f-ac97-e4ae74eda78a" />

- Настроена структура директорий: `app/models`, `app/schemas`, `app/routers`
  <img width="974" height="43" alt="image" src="https://github.com/user-attachments/assets/79543bac-e925-4cd4-9137-cebbf151c03d" />
<img width="974" height="146" alt="image" src="https://github.com/user-attachments/assets/fc1eb24b-1b57-4f2e-a51e-e12525cabd25" />
<img width="974" height="143" alt="image" src="https://github.com/user-attachments/assets/bdbd9a86-be45-4ac3-b003-d59ea11748f8" />
<img width="974" height="167" alt="image" src="https://github.com/user-attachments/assets/74bae5e1-a42d-428e-b5ff-49aa37598795" />

- Создано базовое FastAPI приложение с настройками БД
  <img width="974" height="276" alt="image" src="https://github.com/user-attachments/assets/fddeccca-c934-467f-9724-b84bc6106e46" />

- Сделан первый коммит: `init: базовое FastAPI приложение с настройками БД`
  <img width="974" height="275" alt="image" src="https://github.com/user-attachments/assets/4c2145f7-ebf2-436b-bbcf-aaea0c39a80c" />


### №2 Модели SQLAlchemy
- Создана модель `User` с полями:
  - `id` - первичный ключ
  - `email` - уникальный, обязательный
  - `hashed_password` - обязательный
  - `is_active` - по умолчанию True
<img width="974" height="418" alt="image" src="https://github.com/user-attachments/assets/bcbbf4b6-8efb-489b-bec4-add7e202e8e3" />
<img width="974" height="663" alt="image" src="https://github.com/user-attachments/assets/6671033a-a111-4487-bb03-a8cf4fe735b0" />

- Сделан коммит: `feat: добавлена модель User`
  <img width="974" height="141" alt="image" src="https://github.com/user-attachments/assets/41e87d51-351a-4d86-9102-21fa40d8d8ce" />


### №3 Pydantic схемы и CRUD для пользователей
- Созданы схемы: `User`, `UserCreate`, `UserBase`
- Реализованы эндпоинты:
  - `POST /users/` - создание пользователя
  <img width="974" height="413" alt="image" src="https://github.com/user-attachments/assets/d5cebd3a-9cdf-467c-b1ab-5c9936900172" />

  - `GET /users/` - получение списка пользователей
  <img width="974" height="560" alt="image" src="https://github.com/user-attachments/assets/d903cc1d-ebc4-4b82-a440-8a8897991a52" />

  - `GET /users/{user_id}` - получение одного пользователя
  <img width="974" height="430" alt="image" src="https://github.com/user-attachments/assets/8967bb93-88fa-48da-a627-984eef9792f3" />

- Сделан коммит: `feat: Create и Read для пользователей`
<img width="974" height="138" alt="image" src="https://github.com/user-attachments/assets/14ccdbb0-9ce6-42ad-81a9-5dbdeecf2b65" />


### №4 Модель Item и связь с User
<img width="974" height="440" alt="image" src="https://github.com/user-attachments/assets/ba3fa863-bb26-4138-85e9-3f327277742e" />
<img width="974" height="459" alt="image" src="https://github.com/user-attachments/assets/5bb68b82-b3e7-4c7a-8de2-3bb0515797df" />

- Создана модель `Item` с полями:
  - `id` - первичный ключ
  - `title` - название товара
  - `description` - описание
  - `owner_id` - внешний ключ на `users.id`
- Сделан коммит: `feat: добавлена модель Item и Create и Read для товаров`
<img width="974" height="107" alt="image" src="https://github.com/user-attachments/assets/1d3a121e-c5f9-4588-9ee6-3c55630b16bb" />


### №5 Миграции Alembic
- Инициализирован Alembic
- Настроен `alembic/env.py` для работы с моделями
- Создана первая миграция: `init models`
- Убрано автоматическое создание таблиц из `main.py`
- Сделан коммит: `feat: добавлены миграции Alembic`
<img width="974" height="220" alt="image" src="https://github.com/user-attachments/assets/306f75ff-d6a4-44a4-ba81-f7bb6ac2f3ee" />


### №6 Улучшения
- Добавлено хеширование паролей с `passlib[bcrypt]`
- Добавлены описания эндпоинтов (`summary`, `description`)
<img width="974" height="503" alt="image" src="https://github.com/user-attachments/assets/155b98a3-dc6c-4546-8031-60dc98d2e85d" />

- Сделан коммит: `feat: улучшение документации и хеширование паролей`
<img width="974" height="96" alt="image" src="https://github.com/user-attachments/assets/68e50857-9a22-4ea6-b553-a7b5337a2aac" />


### №7 Самостоятельная работа

#### 7.1 GET /users/{user_id}/items
Получение всех товаров конкретного пользователя
- Коммит: `feat: добавлен эндпоинт GET /users/{user_id}/items`
<img width="974" height="84" alt="image" src="https://github.com/user-attachments/assets/641f3be6-f170-491f-9c4d-df5f3ca94abe" />


#### 7.2 DELETE /items/{item_id}?user_id={user_id}
Удаление товара с проверкой принадлежности пользователю
- Коммит: `feat: добавлен эндпоинт DELETE /items/{item_id} с проверкой владельца`
<img width="974" height="71" alt="image" src="https://github.com/user-attachments/assets/9a3978f8-c1cb-430d-81e6-f084299fa6e5" />


#### 7.3 PUT /items/{item_id}
Обновление информации о товаре
- Коммит: `feat: добавлен эндпоинт PUT /items/{item_id}`
<img width="974" height="86" alt="image" src="https://github.com/user-attachments/assets/10e8ae44-b185-492e-a3f0-3f7f3efa83e9" />


#### 7.4 Логирование запросов
Добавлено логирование всех запросов с использованием `loguru`
- Логи выводятся в консоль и сохраняются в файл `logs/app.log`
- Коммит: `feat: добавлено логирование запросов с loguru`
<img width="974" height="211" alt="image" src="https://github.com/user-attachments/assets/b3107065-8bec-4e72-b4e4-60244ae860bb" />


#### 7.5 DELETE /users/{user_id}
Удаление пользователя с каскадным удалением всех его товаров
- Коммит: `feat: добавлен эндпоинт DELETE /users/{user_id} с каскадным удалением`
<img width="974" height="69" alt="image" src="https://github.com/user-attachments/assets/a5dd4ad9-d9f7-4648-b205-a81cc503f8b0" />


---

## Запуск проекта

```bash
# Клонирование репозитория
git clone <repository-url>
cd NurgaleevaKA

# Создание виртуального окружения
uv venv
source .venv/bin/activate  # Linux/macOS
# .venv\Scripts\activate   # Windows

# Установка зависимостей
uv sync

# Применение миграций
alembic upgrade head

# Запуск приложения
uv run uvicorn app.main:app --reload
