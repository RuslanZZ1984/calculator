from pydantic import BaseModel, ConfigDict

class MemberCreate(BaseModel):
    event_id: int
    user_id: int
    display_name: str

class MemberRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    event_id: int
    user_id: int
    display_name: str