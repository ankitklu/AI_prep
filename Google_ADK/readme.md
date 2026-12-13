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

