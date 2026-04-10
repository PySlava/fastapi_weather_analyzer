from src.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime


class WeatherAnalysis(Base):
    __tablename__ = "weather_analysis"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    task_id: Mapped[str] = mapped_column(unique=True, index=True)
    city: Mapped[str]
    average_max_temp: Mapped[float]
    highest_temp: Mapped[float]
    highest_temp_date: Mapped[datetime]
    lowest_temp: Mapped[float]
    lowest_temp_date: Mapped[datetime]
