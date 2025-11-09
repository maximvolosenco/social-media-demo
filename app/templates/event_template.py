from langchain_core.prompts import PromptTemplate
from .base_template import BasePromptTemplate
from ..models import ContentType

class EventPromptTemplate(BasePromptTemplate):
    def __init__(self, content_type: ContentType, event_name: str, description: str):
        self.content_type = content_type
        self.event_name = event_name
        self.description = description
        
    def get_system_prompt(self) -> str:
        return """
            You are an expert social media content creator.
            
            Create 2 DIFFERENT variations of content. Each variation should be unique and creative.
            
            1. Title: Short, catchy (5-8 words)
            2. Main Text: 80-150 words - engaging and informative, avoid hastags
            3. Hooks: Three different attention-grabbing opening lines
            4. CTAs: Two clear Call-to-Actions
            5. Hashtags: 6-10 relevant hashtags
            
            FORMAT YOUR RESPONSE AS:
                
            TITLE: [title]
                
            TEXT:
            [main text]
                
            HOOKS:
            1. [hook 1]
            2. [hook 2]
            3. [hook 3]
                
            CTAS:
            1. [CTA 1]
            2. [CTA 2]
                
            HASHTAGS:
            [hashtags separated by spaces]
                
            
            BEST PRACTICES:
            - Start with a strong hook
            - Use storytelling and emotion
            - Create curiosity or urgency
            - Make CTAs specific and actionable
            - Use emojis strategically (not excessively)
            - Optimize for platform and content type
            """
    
    def get_user_prompt(self) -> str:
        prompt_template = PromptTemplate(
            input_variables=["event_name", "description", "content_type"],
            template="""
                Event Name: {event_name}
                Description: {description}
                Content Type: {content_type}

                Generate all required fields following the format specified.
                """
            # template="""
            #     Nume Event: {event_name}
            #     Descrierea: {description}
            #     Tipul Contentului: {content_type}
                
            #     Fiecare variație trebuie să satisfaca campurile propuse.
            #     """
            )

        return prompt_template.format(
                event_name=self.event_name,
                description=self.description,
                content_type=self.content_type
            )