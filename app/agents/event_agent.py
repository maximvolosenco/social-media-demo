from langchain_openai import ChatOpenAI
from langchain.agents.structured_output import ToolStrategy

from ..models import EventContentModel, EventContentVariations
from ..templates import EventPromptTemplate
from .base_agent import BaseContentAgent
    
class EventAgent(BaseContentAgent[EventContentModel, EventContentVariations, EventPromptTemplate]):
    def __init__(self, model: ChatOpenAI, content_type: str,  event_name: str, description: str):
        prompt_template = EventPromptTemplate(content_type, event_name, description)
        super().__init__(model, prompt_template)
    
    def _get_response_format(self):
        return ToolStrategy(EventContentVariations)
