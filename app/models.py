from typing import Literal, Optional
from pydantic import BaseModel, Field
Level = Literal['low','medium','high']
class RoadAssessmentInput(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    district: str = Field(default='Not specified', max_length=100)
    road_type: Literal['rural_highway','state_highway','district_road','village_road'] = 'rural_highway'
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    posted_speed_kmh: int = Field(ge=10, le=120)
    curve: Literal['straight','gentle','sharp'] = 'straight'
    lane_width: Literal['narrow','standard','wide'] = 'standard'
    roadside_activity: Level = 'low'
    vulnerable_user_exposure: Level = 'low'
    visibility: Literal['good','moderate','poor'] = 'good'
    surface: Literal['good','fair','poor'] = 'good'
    weather: Literal['clear','rain','fog'] = 'clear'
    intersection_count_per_km: int = Field(default=0, ge=0, le=50)
    notes: Optional[str] = Field(default='', max_length=1000)
