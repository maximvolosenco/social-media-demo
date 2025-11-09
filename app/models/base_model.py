from enum import Enum
from pydantic import BaseModel, Field
from typing import List, Generic, TypeVar

T = TypeVar('T', bound=BaseModel)

class BaseContentModel(BaseModel):
    title: str = Field(description="Content title")
    text: str = Field(description="Content description text")
    hooks: List[str] = Field(
        min_length=3,
        max_length=3,
        description="List of hook phrases"
    )
    hashtags: List[str] = Field(
        min_length=6,
        max_length=10,
        description="List of hashtags"
    )
    ctas: List[str] = Field(
        min_length=2,
        max_length=2,
        description="List of CTAs"
    )


class BaseContentVariations(BaseModel, Generic[T]):
    content_list: List[T] = Field(
        min_length=2,
        max_length=2,
        description="List of different content variations"
    )
    
    def get_content_list(self) -> List[BaseModel]:
        return self.content_list
    
class AgentTypeEnum(Enum):
    EVENT = "Event"
    PROJECT = "Project"
    