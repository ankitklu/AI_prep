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
 