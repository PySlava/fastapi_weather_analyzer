from sqlalchemy import select
from src.celery_app import celery_app
from src.dependencies_db import AsyncSessionDep
from src.models import WeatherAnalysis
from src.schemas import CityRequestSchema
from fastapi import APIRouter, HTTPException
from src.worker import analyze_weather_task

router = APIRouter(prefix="/weather", tags=["weather"])

@router.post("/analyze")
async def create_analyze_task(request: CityRequestSchema):
    task = analyze_weather_task.delay(request.city)
    return {
        "status": "Task created",
        "task_id": task.id,
    }


@router.get("/result/{task_id}")
async def get_weather_result(task_id: str, session: AsyncSessionDep):
    result = await session.execute(
        select(WeatherAnalysis).where(WeatherAnalysis.task_id == task_id)
    )

    db_result = result.scalar_one_or_none()

    if db_result:
        return {
            "status": "completed",
            "data": {
                "city": db_result.city,
                "average_max_temp": db_result.average_max_temp,
                "hottest_day": {
                    "date": db_result.highest_temp_date.date().isoformat(),
                    "temp": db_result.highest_temp,
                },
                "coldest_day": {
                    "date": db_result.lowest_temp_date.date().isoformat(),
                    "temp": db_result.lowest_temp,
                },
            }
        }

    celery_task = celery_app.AsyncResult(task_id)

    if celery_task.state in ["PENDING", "STARTED"]:
        return {
            "status": "processing",
            "message": "Task is still running"
        }

    if celery_task.state == "FAILURE":
        return {
            "status": "failed",
            "message": str(celery_task.info)
        }

    raise HTTPException(status_code=404, detail="Task not found")
