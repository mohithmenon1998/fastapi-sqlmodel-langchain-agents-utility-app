import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from backend.src.api.ai.schemas import EmailMessageSchema

load_dotenv() 

SYSTEM_PROMPT = os.environ.get('SYSTEM_PROMPT')
WEATHER_API_KEY= os.environ.get('WEATHER_API_KEY')
MODEL_PROVIDER = os.environ.get('MODEL_PROVIDER')  
MODEL_NAME = os.environ.get('MODEL_NAME')

if not MODEL_NAME:
    raise NotImplementedError("'MODEL_NAME' not specified in .env")


def get_email_agent():
    """A function that creates a Email Writing Agent and Returns the Agent"""
    chat_model = init_chat_model(model=MODEL_NAME, model_provider=MODEL_PROVIDER)
    email_agent = create_agent(
        model=chat_model,
        system_prompt="You are an helpful ai assistant to write content rich and informative emails based on the topics mentioned in the query and with good vocabulary, do not use markdown only use plain text",
        response_format= EmailMessageSchema
    )
    return email_agent

