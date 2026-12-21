# ToDo-API-BSBO

Практическая работа № 9 по дисциплине «Интероперабельность приложений и систем». REST API для просмотра задач по матрице Эйзенхауэра на Python и FastAPI. Исходный шаблон: [VladykoIra/ToDo-API-BSBO](https://github.com/VladykoIra/ToDo-API-BSBO).

## Технологии
- Python, FastAPI, Uvicorn
- JSON, HTTP, OpenAPI (Swagger UI)
- Временное хранилище данных в памяти

## Запуск (Windows PowerShell)

```powershell
git clone https://github.com/mohammadsoaib456-ship-it/ToDo-API-BSBO.git
cd ToDo-API-BSBO
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m uvicorn main:app --reload
```

Откройте http://127.0.0.1:8000/docs для интерактивного тестирования.

## Маршруты

| Метод | URL | Назначение |
|---|---|---|
| GET | / | Информация об API |
| GET | /tasks | Все задачи |
| GET | /tasks/quadrant/Q1 | Задачи квадранта Q1 (Q1–Q4) |
| GET | /tasks/stats | Статистика по квадрантам и статусам |
| GET | /tasks/status/completed | Выполненные задачи (также pending) |
| GET | /tasks/search?q=проект | Поиск по названию и описанию |
| GET | /tasks/1 | Задача по ID |

Статистика вычисляется по текущему содержимому списка. Поиск не зависит от регистра, корректно обрабатывает пустое описание. Статические маршруты объявлены перед маршрутом с динамическим ID. Ошибки возвращаются в JSON с кодами 400 и 404.

## Автор
Mohammad Soaib Rasooli
