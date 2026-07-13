from pydantic import BaseModel, Field

class TeamBase(BaseModel):
    country_name: str = Field(..., min_length=2, strip_whitespace=True)
    coach_name: str = Field(..., min_length=2, strip_whitespace=True)
    group_name: str = Field(..., min_length=1, max_length=10, strip_whitespace=True)

    points: int = Field(..., ge=0)

class TeamCreate(TeamBase):
    pass

class TeamUpdate(TeamBase):
    pass

class TeamResponse(TeamBase):
    id: int

    class Config:
        from_attributes = True