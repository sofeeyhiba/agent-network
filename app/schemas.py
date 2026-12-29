from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Capability = Literal["research", "analysis", "fact_checking", "writing"]
Permission = Literal["web_search"]


class AgentCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=100)
    owner: str = Field(min_length=1, max_length=100)
    public_key: str = Field(pattern=r"^[0-9a-f]{64}$")
    capabilities: list[Capability] = Field(min_length=1)
    requested_permissions: list[Permission] = []

class AgentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    owner: str
    public_key: str
    capabilities: list[str]
    requested_permissions: list[str]
    reputation: float | None