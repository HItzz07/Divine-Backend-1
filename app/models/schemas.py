from pydantic import BaseModel
from typing import List, Optional

class UserRequest(BaseModel):
    text: str
    age: int
    language: Optional[str] = "English"

class DivineResponse(BaseModel):
    verse_sanskrit_english: str
    translation: Optional[str] = None
    personalized_wisdom: str
    reflection_question: str
    metadata: Optional[dict] = None
