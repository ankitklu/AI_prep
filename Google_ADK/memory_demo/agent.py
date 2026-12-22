from google.adk.agents.llm_agent import Agent
from google.adk.tools import load_memory
from google.adk.agents.callback_context import CallbackContext

# WRITE: after every reply, save this session into memory.
# adk web never saves to memory on its own.
async def save_to_memory(callback_context: CallbackContext)-> None:
    await callback_context.add_session_to_memory()


root_agent = Agent(
    model='gemini-3.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction=('You are the order assistant at CampusX Cafe.'
    'If the customer mentions an earlier visit (their usual order,preference or allergies), call load_memory first.'
    'Search with short keywords like "coffee" or "peanuts".'
    'Keep replies short.'
    ),
    tools=[load_memory],
    after_agent_callback=save_to_memory
)
