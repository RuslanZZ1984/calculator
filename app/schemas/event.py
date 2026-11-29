from pydantic import BaseModel, ConfigDict
from typing import Optional

class EventCreate(BaseModel):
    title: str
    owner_id: Optional[int] = None

class EventRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    owner_id: int