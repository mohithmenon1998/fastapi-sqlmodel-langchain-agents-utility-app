from pydantic import BaseModel, Field

class EmailMessageSchema(BaseModel):
    subject : str = Field(description= "the subject of the email")
    contents : str = Field(description= "the body of the email")
    invalid_requests : bool | None = Field(default=False)    
