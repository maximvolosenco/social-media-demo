from langchain_core.prompts import PromptTemplate
from ..models import PlatformEnum, ProjectContextEnum
from .base_template import BasePromptTemplate
from ..utils import get_logger


class ProjectPromptTemplate(BasePromptTemplate):
    def __init__(self,  project_name: str, project_context: ProjectContextEnum, platform: PlatformEnum, message_tone: str):
        self.logger = get_logger(__name__)
        self.project_name = project_name
        self.project_context = project_context
        self.platform = platform
        self.message_tone = message_tone
        
    def get_system_prompt(self) -> str:
        prompt_template = PromptTemplate(
            input_variables=["platform_prompt", "project_context_prompt"],
            template="""
            You are an expert social media content creator specializing in project communications.
            

            Create EXACTLY 2 DIFFERENT variations of content. Each variation MUST be unique with:
            - Different angle/approach
            - Different tone and messaging strategy
            - Different hooks and CTAs
            - Platform-specific optimization

            For EACH of the 2 variations, generate:
            1. Title: Platform-appropriate, catchy (5-10 words)
            2. Main Text: Adapted to platform best practices (length varies by platform), avoid hastags
            3. Hooks: Three different attention-grabbing opening lines
            4. CTAs: Two clear Call-to-Actions
            5. Hashtags: 6-10 relevant hashtags (appropriate for platform)

            PLATFORM-SPECIFIC OPTIMIZATION:

            {platform_prompt}

            CONTEXT-SPECIFIC GUIDELINES:

            {project_context_prompt}

            Make each variation DISTINCTLY different while maintaining brand consistency.
            """
            )

        return prompt_template.format(
                platform_prompt=self.__get_platform_prompt(),
                project_context_prompt=self.__get_context_prompt()
            )
    
    def get_user_prompt(self) -> str:
        prompt_template = PromptTemplate(
            input_variables=["project_name", "project_context", "platform", "message_tone"],
            # template="""
            #     Nume Proiect: {project_name}
            #     Context: {project_context}
            #     Platformă: {platform}
            #     Ton/CTA: {message_tone}
                
            #     Fiecare variație trebuie să urmeze ghidurile specifice platformei și conținutului.
            #     """
            template="""
                Create 2 unique social media content variations for this project:
                Project Name: {project_name}
                Context: {project_context}
                Platform: {platform}
                Message/CTA/Tone: {message_tone}

                Generate 2 complete and distinct variations optimized for {platform} and {project_context} context.
                Each variation should follow the platform-specific and context-specific guidelines.
                """
            )

        return prompt_template.format(
                project_name=self.project_name,
                project_context=self.project_context,
                platform=self.platform,
                message_tone=self.message_tone
            )
        
    def __get_platform_prompt(self) -> str:
        self.logger.info(f"Decide prompt based on platform selected.")
        match self.platform:
            case PlatformEnum.INSTAGRAM.value:
                return """
                    Instagram:
                    - Visual and engaging language
                    - Emoji-friendly (use strategically)
                    - Hashtag-heavy (8-10 hashtags)
                    - Shorter text (100-150 words)
                    - Story-style formatting
                    """
            case PlatformEnum.FACEBOOK.value:
                return """
                    Facebook:
                    - Conversational tone
                    - Community-focused messaging
                    - Longer text acceptable (150-200 words)
                    - Encourage comments and shares
                    - Less hashtag-focused (3-5 hashtags)
                    """
            case PlatformEnum.LINKEDIN.value:
                return """
                    LinkedIn:
                    - Professional and authoritative
                    - Industry insights and thought leadership
                    - Detailed content (200-300 words)
                    - Data-driven when possible
                    - Professional hashtags (5-7 hashtags)
                    - Focus on career/business value
                    """
            case PlatformEnum.EMAIL.value:
                return """
                    Email:
                    - Clear subject line as title
                    - Structured with sections
                    - Personal and direct tone
                    - Longer content (200-400 words)
                    - Strong, singular CTA
                    - No hashtags needed
                    """
            case _:
                return ""
            
    def __get_context_prompt(self) -> str:
        self.logger.info(f"Decide prompt based on project context selected.")
        match self.platform:
            case ProjectContextEnum.LAUNCH.value:
                return """
                    Launch:
                    - Excitement and anticipation
                    - Clear value proposition
                    - Strong call-to-action
                    - Create FOMO
                    - Highlight what's new
                    """
            case ProjectContextEnum.REMINDER.value:
                return """
                    Reminder:
                    - Urgency without pressure
                    - Recap key benefits
                    - Address potential barriers
                    - Time-sensitive messaging
                    - Friendly nudge tone
                    """
            case ProjectContextEnum.FOLLOW_UP.value:
                return """
                    Follow-up:
                    - Reference previous interaction
                    - Update on progress/news
                    - Show continued value
                    - Nurture relationship
                    - Next steps clear
                    """
            case ProjectContextEnum.TESTIMONIAL.value:
                return """
                    Testimonial:
                    - Authentic voice
                    - Specific results/impact
                    - Relatable story
                    - Social proof emphasis
                    - Inspire trust
                    """
            case ProjectContextEnum.NEWS.value:
                return """
                    News/Update:
                    - Clear and informative
                    - Relevant to audience
                    - Timely delivery
                    - Build on previous context
                    - Forward-looking
                    """
            case _:
                return ""