from typing import List
from fastapi import APIRouter, Depends 
from sqlmodel import Session, select
from .models import ChatMessagePayload, ChatMessage, ChatRecentMessagePayload, AgentEmailLogs, AgentEmailLogsResponse
from backend.src.api.db import get_session
from backend.src.api.ai.services import generate_email_message
from backend.src.api.ai.schemas import EmailMessageSchema
router = APIRouter()


@router.get("/healthz")
def chat_healthz():
    return {"route_branch":"chats",
            "status": "ok"}

@router.get("/recents/", response_model=List[ChatRecentMessagePayload])
def chat_list_message(session: Session = Depends(get_session)):
    query = select(ChatMessage)
    results = session.exec(statement= query).fetchall()[:10]
    return results
 
@router.post("/create/", response_model= AgentEmailLogsResponse)
def chat_create_message(payload: ChatMessagePayload, session: Session = Depends(get_session)):
    
    response = generate_email_message(payload.message)
    response_data = response.model_dump()
    payload_data = payload.model_dump() 
    data =  {"user_message" : payload_data["message"], "agent_response" : response_data}  
    obj = AgentEmailLogs.model_validate(data)    
    
    session.add(obj)
    session.commit()
    session.refresh(obj)
    return obj
