# Главный файл приложения
from datetime import datetime
from typing import Any, Dict, List

from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="ToDo лист API",
    description="API для управления задачами с использованием матрицы Эйзенхауэра",
    version="1.0.0",
    contact={"name": "Mohammad Soaib Rasooli"},
)

# Временное хранилище из исходного проекта
tasks_db: List[Dict[str, Any]] = [
    {
        "id": 1,
        "title": "Сдать проект по FastAPI",
        "description": "Завершить разработку API и написать документацию",
        "is_important": True,
        "is_urgent": True,
        "quadrant": "Q1",
        "completed": False,
        "created_at": datetime.now(),
    },
    {
        "id": 2,
        "title": "Изучить SQLAlchemy",
        "description": "Прочитать документацию и попробовать примеры",
        "is_important": True,
        "is_urgent": False,
        "quadrant": "Q2",
        "completed": False,
        "created_at": datetime.now(),
    },
    {
        "id": 3,
        "title": "Сходить на лекцию",
        "description": None,
        "is_important": False,
        "is_urgent": True,
        "quadrant": "Q3",
        "completed": False,
        "created_at": datetime.now(),
    },
    {
        "id": 4,
        "title": "Посмотреть сериал",
        "description": "Новый сезон любимого сериала",
        "is_important": False,
        "is_urgent": False,
        "quadrant": "Q4",
        "completed": True,
        "created_at": datetime.now(),
    },
]

QUADRANTS = ("Q1", "Q2", "Q3", "Q4")


@app.get("/")
async def root() -> dict:
    return {
        "title": app.title,
        "description": app.description,
        "version": app.version,
        "contact": app.contact,
    }


@app.get("/tasks")
async def get_all_tasks() -> dict:
    return {"count": len(tasks_db), "tasks": tasks_db}


@app.get("/tasks/quadrant/{quadrant}")
async def get_tasks_by_quadrant(quadrant: str) -> dict:
    if quadrant not in QUADRANTS:
        raise HTTPException(
            status_code=400,
            detail="Неверный квадрант. Используйте: Q1, Q2, Q3, Q4",
        )
    filtered = [task for task in tasks_db if task["quadrant"] == quadrant]
    return {"quadrant": quadrant, "count": len(filtered), "tasks": filtered}


# Статические маршруты должны предшествовать /tasks/{task_id}.
@app.get("/tasks/stats")
async def get_tasks_stats() -> dict:
    completed = sum(1 for task in tasks_db if task["completed"])
    return {
        "total_tasks": len(tasks_db),
        "by_quadrant": {
            q: sum(1 for task in tasks_db if task["quadrant"] == q)
            for q in QUADRANTS
        },
        "by_status": {
            "completed": completed,
            "pending": len(tasks_db) - completed,
        },
    }


@app.get("/tasks/status/{status}")
async def get_tasks_by_status(status: str) -> dict:
    if status not in ("completed", "pending"):
        raise HTTPException(status_code=404, detail="Статус не найден")
    is_completed = status == "completed"
    filtered = [task for task in tasks_db if task["completed"] == is_completed]
    return {"status": status, "count": len(filtered), "tasks": filtered}


@app.get("/tasks/search")
async def search_tasks(q: str) -> dict:
    query = q.strip()
    if len(query) < 2:
        raise HTTPException(status_code=400, detail="Минимум 2 символа")
    key = query.casefold()
    filtered = [
        task for task in tasks_db
        if key in task["title"].casefold()
        or key in (task["description"] or "").casefold()
    ]
    if not filtered:
        raise HTTPException(status_code=404, detail="Задачи не найдены")
    return {"query": query, "count": len(filtered), "tasks": filtered}


@app.get("/tasks/{task_id}")
async def get_task_by_id(task_id: int) -> dict:
    for task in tasks_db:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail="Задача не найдена")
