from strands import Agent
from strands.models.ollama import OllamaModel
from strands_tools import http_request

# Create an Ollama model instance
ollama_model = OllamaModel(
    host="http://localhost:11434",
    model_id="llama3.2:1b"   #
)
system_prompt = "you can use tools wherever needed and make API Calls to free api that doesnt need api keys"

agent = Agent(model=ollama_model,
              system_prompt=system_prompt,
               tools=())

user_input = input("you:")
agent(user_input)

