from enum import Enum
from pydantic import Field
from .base_model import BaseContentModel, BaseContentVariations

class ProjectContentModel(BaseContentModel):
    title: str = Field(description="Project title")
    text: str = Field(description="Project description text")
    
class ProjectContentVariations(BaseContentVariations[ProjectContentModel]):
    pass
    
class ProjectContextEnum(Enum):
    LAUNCH = "Launch"
    REMINDER = "Reminder"
    FOLLOW_UP = "Follow-up"
    TESTIMONIAL = "Testimonial"
    NEWS = "News"
    
class PlatformEnum(Enum):
    INSTAGRAM = "Instagram"
    FACEBOOK = "Facebook"
    LINKEDIN = "LinkedIn"
    EMAIL = "Email"
