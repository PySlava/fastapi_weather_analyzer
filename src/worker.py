from src.celery_app import celery_app
from src.database import sync_session_factory
import httpx
from src.models import WeatherAnalysis


@celery_app.task(bind=True)
def analyze_weather_task(self, city_name: str):
    task_id = self.request.id

    geo_url = (
        f"https://geocoding-api.open-meteo.com/v1/search"
        f"?name={city_name}&count=1"
    )

    try:
        with httpx.Client(timeout=10) as client:
            geo_result = client.get(geo_url).json()

            if not geo_result.get("results"):
                raise ValueError("City not found")

            location = geo_result["results"][0]
            lat, lon = location["latitude"], location["longitude"]

            weather_url = (
                f"https://api.open-meteo.com/v1/forecast?"
                f"latitude={lat}&longitude={lon}&"
                f"daily=temperature_2m_max,temperature_2m_min&"
                f"past_days=30&forecast_days=1"
            )

            weather_result = client.get(weather_url).json()

        daily = weather_result.get("daily")

        if not daily:
            raise ValueError("Invalid weather API response")

        max_temps = daily["temperature_2m_max"]
        min_temps = daily["temperature_2m_min"]
        dates = daily["time"]

        avg_max = sum(max_temps) / len(max_temps)

        highest_temp = max(max_temps)
        highest_temp_date = dates[max_temps.index(highest_temp)]

        lowest_temp = min(min_temps)
        lowest_temp_date = dates[min_temps.index(lowest_temp)]

        with sync_session_factory() as connection:
            result = WeatherAnalysis(
                task_id=task_id,
                city=city_name,
                average_max_temp=round(avg_max, 1),
                highest_temp=highest_temp,
                highest_temp_date=highest_temp_date,
                lowest_temp=lowest_temp,
                lowest_temp_date=lowest_temp_date,
            )

            connection.add(result)
            connection.commit()

        return {
            "status": "success",
            "task_id": task_id
        }

    except Exception as e:
        raise e

