from abc import ABC, abstractmethod
from typing import Generic, TypeVar
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from ..models import BaseContentModel, BaseContentVariations
from ..templates import BasePromptTemplate

T = TypeVar('T', bound="BaseContentModel")
V = TypeVar('V', bound="BaseContentVariations")
P = TypeVar('P', bound="BasePromptTemplate")

class BaseContentAgent(ABC, Generic[T, V, P]):
    def __init__(self, model: ChatOpenAI, prompt_template: P):
        self.prompt_template = prompt_template
        self.agent = create_agent(
            model=model,
            response_format=self._get_response_format(),
            system_prompt=self.prompt_template.get_system_prompt()
        )
    
    @abstractmethod
    def _get_response_format(self):
        pass

    def get_content_list(self) -> list[T]:
        result = self.agent.invoke({
            "messages": [
                {"role": "user", "content": self.prompt_template.get_user_prompt()}
            ]
        })
        
        variants: V = result["structured_response"]
        return variants.get_content_list()