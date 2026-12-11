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

