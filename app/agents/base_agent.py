from abc import ABC, abstractmethod
from typing import Generic, TypeVar
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from ..models import BaseContentModel, BaseContentVariations
from ..templates import BasePromptTemplate
from ..utils import get_logger

T = TypeVar('T', bound="BaseContentModel")
V = TypeVar('V', bound="BaseContentVariations")
P = TypeVar('P', bound="BasePromptTemplate")

class BaseContentAgent(ABC, Generic[T, V, P]):
    def __init__(self, model: ChatOpenAI, prompt_template: P):
        self.logger = get_logger(__name__)
        self.prompt_template = prompt_template
        self.model = model
    
    @abstractmethod
    def _get_response_format(self):
        pass

    def get_content_list(self) -> list[T]:
        agent = self.__create_agent()
        if not agent:
            return []
        
        try:
            result = agent.invoke({
                "messages": [
                    {"role": "user", "content": self.prompt_template.get_user_prompt()}
                ]
            })
        except Exception as e:
            self.logger.error(f"Failed to invoke agent with issue\n{e}")
            return []
        
        variants: V = result.get("structured_response", None)
        if not variants:
            self.logger.error("Failed to get 'structured_response' from invoke result!")
            return []
        
        content_list = variants.get_content_list()
        self.logger.info(f"Generated {len(content_list)} results.")
        return content_list
    
    def __create_agent(self):
        self.logger.info("Creating agent...")
        try:
            agent = create_agent(
                model=self.model,
                response_format=self._get_response_format(),
                system_prompt=self.prompt_template.get_system_prompt()
            )
        except Exception as e:
            self.logger.error(f"Failed to create agent, please check the error:\n{e}")
            return
        
        self.logger.info("Agent created.")
        return agent