from langchain_openai import ChatOpenAI
from langchain.agents.structured_output import ToolStrategy

from ..models import ProjectContentModel, ProjectContentVariations, ProjectContextEnum, PlatformEnum
from ..templates import ProjectPromptTemplate
from .base_agent import BaseContentAgent

class ProjectAgent(BaseContentAgent[ProjectContentModel, ProjectContentVariations, ProjectPromptTemplate]):
    def __init__(self, model: ChatOpenAI, project_name: str, project_context: ProjectContextEnum, platform: PlatformEnum, message_tone: str):
        prompt_template = ProjectPromptTemplate(project_name, project_context, platform, message_tone)
        super().__init__(model, prompt_template)
        
    def _get_response_format(self):
        return ToolStrategy(ProjectContentVariations)