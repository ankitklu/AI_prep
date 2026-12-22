# Plan of Action
1. Run 1st Agent
2. Switch models -> Gemini -> OPenAI -> Ollama -> Groq

# Steps
1. Create a folder
2. Createa a virtual env - python3 -m venv .venv
3. Acrivate - source .venv/bin/activate
4. Install google adk - pip install google-adk
5. adk command -> check adk version- adk --version
6. Create a new project - adk init <project_name>
7. Get Gemin iAPI key
8. Run the agetn - adk run ankit_bot
9. Run the web interface - adk web
10. Run the API serive - adk api_server
11. Run with other models
    a. pip install litellm
    b. Add - > mdoel = LiteLLM(model= "openai/gpt-4o", api_key = "<your_openai_api_key)
    c. Get OpenAI API key and add to .env
12. Add model config
    a. generate_content_config. = types.GenerateContentConfig(
        model = "openai/gpt-4o",
        temperature = 0.7,
        max_tokens = 1000
    )

# Tools in Google ADK
* 4 Major Tool Types: Retrieval, Computation, File Access & External Actions

## ADK Runner
- we jsut have to setup an LLM and the Tool and the middlemen logic is not needed to be written. The ADK Runner will handle the middlemen logic and the tool usage.
- THe Runner will give the LLM all the tools and the tool usage logic and the LLM will decide which tool to use and how to use it. The LLM will also decide when to stop using the tools and when to return the final answer.
- We have to practically write zero code.
- in LangChain and LangGraph many of the control flow were written by us.

## Which all tools of ADK can we use ?
- Function Tools:- You writ ethe code for a specific job and give it to your agent
                -  A function ant checks a studen's homework and gives the result.

- Built IN tools: BuiltInCodeExecutor, google_search
- Third Party tools
- Regular Function Tool
- Long RUnning Function Tool - Starts a slow task; the result arrives later and the agent isn't stuck waiting. Asking a manager to approve a refund and waiting for their reply
- Agent as a Tool - Hands the question to another specialist agent and bring its answer back , A support agent asksa refund specialist agent to assess a request.
 
 # MCP in Google ADK
- MCP is a tool that allows you to run multiple agents in parallel and combine their results.
- WE need to do pip install "google-adk[mcp]" to use MCP

- so, here, in tools=[], we can add multiple agents and the MCP will run them in parallel and combine their results.
- we use McpToolset(
    tools=[
        AgentTool(agent=agent1),
        AgentTool(agent=agent2),
        AgentTool(agent=agent3),
    ],
    combine_tool=CombineTool(
        tools=[agent1, agent2, agent3],
        combine_function=combine_function,
    ),
)
- McpToolset is a class that takes a list of tools and a combine tool. The combine tool is a tool that takes the results of the tools and combines them into a single result.

## How to connect with remore MCP server ?
- It works on 
    - 1. Create a remote MCP server
    - 2. Connect to the remote MCP server from your local agent
- StreamableHTTP
- Auth

# StructuredOutput in Google ADK
- StructuredOutput is a tool that allows you to define a schema for the output of your agent
- The agent will then validate the output against the schema and return an error if the output does not match the schema.
- We can use Pydantic models to define the schema for the output of our agent.
- We can implement StructuredOutput in our agent by using the StructuredOutput tool and passing it a Pydantic model.

```python
from pydantic import BaseModel

class CourseInfo(BaseModel):
    title: str
    description: str
    instructor: str
    duration: int

root_agent = Agent(
    name = "root_agent",
    model = model,
    instructions = "You are a course information agent. You will provide information about courses.",
    output_schema = CourseInfo
)
```

# SESSIONS, RUNNERS and EVENT DRIVEN ARCHITECTURE in Google ADK
- Sessions are a way to keep track of the state of an agent across multiple runs.
- Runners are a way to run an agent in a specific context.
- Event Driven Architecture is a way to design an agent that responds to events.
- Since LLM is Stateless, we need to maintain the state of the agent across multiple runs. We can do this by using Sessions.

- In one event, 
    - we can run multiple agents in parallel and combine their results.
    - we can run an agent and wait for its result before running the next agent.
    - we can run an agent and return its result immediately without waiting for it to finish.

    - Event ID, Invocation ID, Branch, Timestamp, Author are some of the metadata that we can use to keep track of the state of an agent across multiple runs.

## What is a Session Service ?
- We now know a session holds a conversation, and its history is a lsit of events. But two questions remain:
* Where are session stored ? In memory in a afile, in a database, in the cloud?
* Who creates them, fetches them, adds new event to them and deletes them ?

THe answer to bot is the SessionService.

A SessionService is the componenet that store session and manages them:
it create, retrieves, updates and deletes them.

### What it does ?
- create_session() - creates a new session and returns its ID
- get_session(session_id) - retrieves a session by its ID
- update_session(session_id, event) - adds a new event to a session
- delete_session(session_id) - deletes a session by its ID
- append_event(session_id, event) - adds a new event to a session

### Types of SessionService
- InMemorySessionService - stores sessions in memory -> Python Memory (RAM) -> It doesn't survive restart.
- FileSessionService - stores sessions in a file
- DatabaseSessionService - stores sessions in a database
- VertexSessionService - stores sessions in the cloud

## RUNNERS
The Runner is the part fo ASK that executes a conversation turn.
You give it a user's message and say which session it belongs to.
I does all the work needed to producr an answer, and records every step in that session.

## How to create a Runner ?
- We can create a Runner by using the Runner class and passing it a SessionService and an
    Agent.
    
    ```python
    from google_adk import Runner, InMemorySessionService
    session_service = InMemorySessionService()
    runner = Runner(session_service=session_service, agent=root_agent, app_name="root_agent_app")

    runner.run(user_id= "ankit", session_id="session_1", message="Hello, I want to know about the course on Python programming.")
    

# Memory - SHort Term Memory and Long Term Memory

What it holds , Named Key Value Pairs, Memory

- Planned in advance -> Yes, you choose the keys -> No, whatever was said is kept
- How it's written -> Your tool or code sets a key -> add_session_to_memory/add_events_to_memory

- How the agent reads it ? Directly e.g. {user: diet} in the instruction -> By searching: load_memory/preload_memory
- What the model gets -> The exact value, every turn -> Onlly the search results, when searched
- Precision -> Exact, no mistakes -> Approximate, may be wrong
- Lasts -> Until the session is deleted -> Forever, until deleted
- Stored by -> SessionService -> MemoryService
Cade exmaple -> user:diet="vegan" -> user:diet= "vegan", user:age="30", user:location="NYC" -> "allergic to peanuts", "less sweet"

## How Memory Works ?

Store
- Session (the conversation stores as events) -> Your Code (application ot callback decides when to save) -> Calls Memory Service (add_session_to_memory(), add_events_to_memory()) -> Stores in the Storage(in-memory * SQLite Memory bank)

## Retrieve

New Session ("Can i have my usual Coffee? ") -> uses Memroy Tool (load_memory or preload_memory()) -> calls Memory Service (search_memory(query) this user's memories only) -> returns Answer ("Sure, less sweet, like last time.")

## VertexAIMemoryBank

Step 1: Create a Google Cloud Project
1. Go to console.cloud.google.com
2. Click the project dropdown at the top, then New Project.
3. Name it, e.g adk-memory-demo, and click Create.
4. Note the project ID shown under the name, e.g. adk-memory-demo-123456. you will need it later.

Step 2: Turn on billing

Step 3: Install the glcloud command-line tool

Step 4: Log in and select your project

Step 5: Enable the Vertex AI API

