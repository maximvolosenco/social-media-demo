from enum import Enum
from pydantic import Field
from .base_model import BaseContentModel, BaseContentVariations

class EventContentModel(BaseContentModel):
    title: str = Field(description="Event title")
    text: str = Field(description="Event description text")
    
class EventContentVariations(BaseContentVariations[EventContentModel]):
    pass
    
class ContentType(Enum):
    STORIES = "Stories"
    RECAP = "Recap"
    REEL = "Reel"
    CARUSEL = "Carusel"