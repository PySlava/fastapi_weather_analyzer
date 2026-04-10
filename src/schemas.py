from pydantic import BaseModel, Field


class CityRequestSchema(BaseModel):
    city: str = Field(min_length=2, max_length=100)
