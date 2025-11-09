from abc import ABC, abstractmethod
from langchain_core.prompts import PromptTemplate

class BasePromptTemplate(ABC):
    @abstractmethod
    def get_system_prompt(self) -> str:
        pass
    
    @abstractmethod
    def get_user_prompt(self) -> str:
        pass