
import os
import uvicorn

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
# from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv
from fastapi import FastAPI
from langserve import add_routes

# Load environment variables
load_dotenv()

# Load environment variables
# _ = load_dotenv(find_dotenv(), override=True)

# openai_api_key = os.environ["OPENAI_API_KEY"]
# print("Environment file:", find_dotenv())
print("API key loaded:", bool(os.environ.get("GOOGLE_API_KEY")))

# Initialize the language model
# llm = ChatOpenAI(model="gpt-4o")

# Initialize the Gemini language model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash"
)


# Initialize output parser
parser = StrOutputParser()


# Define system prompt
# system_template = "Translate the following into {language}:"
system_template = """
You are a professional translation assistant.
Translate the user's text into {language}.
Return only the translated text.
Do not provide explanations, alternatives, notes or additional commentary.
Preserve the original meaning and tone.
"""


# Create chat prompt template
prompt_template = ChatPromptTemplate.from_messages([
    ("system", system_template),
    ("user", "{text}")
])


# Create LangChain chain
chain = prompt_template | llm | parser


# Initialize FastAPI application
app = FastAPI(
    title="simpleTranslator",
    version="1.0",
    description="A simple API server using LangChain's Runnable interfaces"
)


# Expose LangChain chain through FastAPI
add_routes(
    app,
    chain,
    path="/chain"
)


# Run the application
if __name__ == "__main__":
    uvicorn.run(
        app,
        host="localhost",
        port=8000
    )
