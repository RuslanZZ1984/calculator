from pydantic import BaseModel, ConfigDict

class SplitCreate(BaseModel):
    expense_id: int
    member_id: int
    amount: float

class SplitRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    expense_id: int
    member_id: int
    amount: float