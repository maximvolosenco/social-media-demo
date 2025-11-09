import os
import streamlit as st
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

from app.agents import EventAgent, ProjectAgent
from app.models import AgentTypeEnum, ProjectContextEnum, PlatformEnum, ContentType, BaseContentModel
from app.utils import get_logger

class App:
    def __init__(self):
        self.logger = get_logger(__name__)
        self.st = st        
        self.content_list = []
        
    def run(self):
        self.st.set_page_config(layout="wide")
        _, content, _ = st.columns(spec=[1, 4, 1])
        
        with content:
            insert_area, output_area = self.st.columns(spec=[1, 1.5], gap="small")
            with insert_area:
                self.st.selectbox(
                    label="Select agent type:",
                    options=[item.value for item in AgentTypeEnum],
                    key="agent_type",
                    index=0
                )
                if self.st.session_state.get("agent_type") == AgentTypeEnum.EVENT.value:
                    self.st.selectbox(
                        label="Select event type:",
                        options=[item.value for item in ContentType],
                        key="event_type",
                        index=0
                    )
                    
                    self.st.text_area(
                        label="Event name:",
                        key="event_name",
                        height=100
                    )
                    
                    self.st.text_area(
                        label="Event description:",
                        key="event_description",
                        height=300
                    )
                    
                else:
                    self.st.selectbox(
                        label="Select project context:",
                        options=[item.value for item in ProjectContextEnum],
                        key="project_context",
                        index=0
                    )
                    
                    self.st.selectbox(
                        label="Select platform:",
                        options=[item.value for item in PlatformEnum],
                        key="platform",
                        index=0
                    )
                    
                    self.st.text_area(
                        label="Project name:",
                        key="project_name"
                    )
                    
                    self.st.text_area(
                        label="Project details:",
                        key="project_details"
                    )
                
                if self.st.button(label="Generate content"):
                    self.__generate_content()
                    
            with output_area:
                if not self.content_list:
                    self.st.text_area(
                        label="Result",
                        value="",
                        key="output_text_area",
                        height=500,
                        disabled=True
                    )
                else:
                    if not self.content_list:
                            self.st.text_area(
                            label="Result",
                            value="Something went wrong please try again in few moments.",
                            key="output_text_area",
                            height=500,
                            disabled=True
                        )
                            
                    for index, content in enumerate(self.content_list):
                        self.st.text_area(
                            label=f"Varianta {index + 1}",
                            value=self.__get_content_text(content),
                            key=f"output_text_area_{index}",
                            height=500,
                            disabled=True
                        )
                
    def __get_model(self):
        self.logger.info("Define LLM model.")
        self.logger.info(f"{os.getenv('MODEL_NAME')} model is used.")
        load_dotenv()
        return ChatOpenAI(
            model=os.getenv("MODEL_NAME"),
            temperature=0.7,
            api_key=os.getenv("OPEN_AI_KEY")
        )
        
    def __generate_content(self) -> None:
        model = self.__get_model()
        if self.st.session_state.get("agent_type") == AgentTypeEnum.EVENT.value:
            event_type = self.st.session_state.get("event_type")
            event_name = self.st.session_state.get("event_name")
            event_description = self.st.session_state.get("event_description")
            
            self.logger.info("Creating event agent...")
            event_agent = EventAgent(model, event_type, event_name, event_description)
            self.logger.info(f"Generating variants for Event Name: {event_name}, Event Type: {event_type}, Event Description: {event_description} ")
            self.content_list = event_agent.get_content_list()
            if not self.content_list:
                self.logger.error("Empty result on event content creating.")
        else:            
            project_context = self.st.session_state.get("project_context")
            platform = self.st.session_state.get("platform")
            project_name = self.st.session_state.get("project_name")
            project_details = self.st.session_state.get("project_details")
            
            self.logger.info("Creating project agent...")
            project_agent = ProjectAgent(model, project_name, project_context, platform, project_details)
            
            self.logger.info(f"Generating variants for Project Name: {project_name}, Project Context: {project_context}, Platform: {platform}, Project Details: {project_details} ")
            self.content_list = project_agent.get_content_list()
            if not self.content_list:
                self.logger.error("Empty result on project content creating.")
            
    def __get_content_text(self, content_model: BaseContentModel) -> str:
        return (
            f"TITLE: \n\t{content_model.title} \n\n"
            f"TEXT: \n\t{content_model.text} \n\n"
            f"HOOKS: \n{self.__get_enumerated_list(content_model.hooks)}\n\n"
            f"HASHTAGS: \n{self.__get_enumerated_list(content_model.hashtags)} \n\n"
            f"CTAs: \n{self.__get_enumerated_list(content_model.ctas)}"
        )

    def __get_enumerated_list(self, str_list: list[str]) -> str:
        if str_list:
            return "\n".join([f"\t{index}. {item}." for index, item in enumerate(str_list, 1)])

        return ""
    
    
if __name__ == "__main__":
    app = App()
    app.run()