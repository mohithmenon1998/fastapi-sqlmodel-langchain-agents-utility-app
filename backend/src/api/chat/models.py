import uuid
from typing import Dict
from datetime import datetime, timezone
from sqlmodel import SQLModel, Field, DateTime, Column, JSON
from backend.src.api.ai.schemas import EmailMessageSchema


def get_utc_now():
    return datetime.now().replace(tzinfo=timezone.utc)

class ChatRecentMessagePayload(SQLModel):
    message : str
    created_at : datetime = Field(default= None)

class ChatMessagePayload(SQLModel):
    message : str
    
class ChatMessage(SQLModel, table = True):
    id : uuid.UUID = Field( default_factory= uuid.uuid4, primary_key= True)
    message : str
    created_at : datetime = Field(default_factory= get_utc_now, sa_type= DateTime(timezone=True), primary_key=False, nullable= False)

class AgentEmailLogs(SQLModel, table = True):
    id : uuid.UUID = Field( default_factory= uuid.uuid4, primary_key= True)
    created_at : datetime = Field(default_factory= get_utc_now, sa_type= DateTime(timezone=True), primary_key=False, nullable= False)
    user_message : str
    agent_response : Dict = Field(sa_column=Column(JSON)) 
      
class AgentEmailLogsResponse(SQLModel):
    
    created_at : datetime = Field(default_factory= get_utc_now, sa_type= DateTime(timezone=True), primary_key=False, nullable= False)
    user_message : str
    agent_response : Dict = Field(sa_column=Column(JSON))
      
     