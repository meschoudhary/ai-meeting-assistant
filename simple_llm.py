"""Small example showing how to call a local Ollama model with LangChain."""

# Import Ollama integration for LangChain.
from langchain_ollama import ChatOllama

# Import prompt template
from langchain_core.prompts import PromptTemplate

# Configure generation parameters. These values control how predictable and
# how long the model response is; they can be adjusted for other experiments.
parameters = {
    "temperature": 0.5,
    "top_k": 50,
    "top_p": 1.0,
    "num_predict": 512,
}

# Ollama must have this model available locally before this script is run.
model_id = "llama3.2"

# Create a LangChain chat-model wrapper around the local Ollama model.
llama_llm = ChatOllama(
    model=model_id,
    temperature=parameters["temperature"],
    top_k=parameters["top_k"],
    top_p=parameters["top_p"],
    num_predict=parameters["num_predict"],
)

# A PromptTemplate is useful when a prompt will later receive variables. This
# example uses a fixed prompt to keep the LangChain wiring easy to follow.
prompt = PromptTemplate.from_template(
    "How to read a book effectively?"
)

# The pipe operator composes the prompt and model into one runnable chain.
chain = prompt | llama_llm

# Invoke the chain. No template variables are required for this fixed prompt.
response = chain.invoke({})

# ChatOllama returns an AIMessage; its content property contains the text.
print(response.content)
