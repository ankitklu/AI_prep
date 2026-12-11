from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLLM

root_agent = Agent(
    # model='gemini-3.5-flash-lite',
    model= LiteLLM(model = 'gemini-3.5-flash-lite'),
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
)

