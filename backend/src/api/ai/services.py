from backend.src.api.ai.llms import get_email_agent
from backend.src.api.ai.schemas import EmailMessageSchema


def generate_email_message(query: str) -> EmailMessageSchema:
    
    messages = {"messages": [{"role": "user", "content": query}]}
    email_agent = get_email_agent()
    result = email_agent.invoke(messages)
    
    return result["structured_response"]