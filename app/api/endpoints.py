from fastapi import APIRouter, HTTPException
from app.models.schemas import UserRequest, DivineResponse
from app.services.wisdom_service import get_divine_guidance

router = APIRouter(prefix="/api/v1")

@router.post("/reflect", response_model=DivineResponse)
async def reflect(request: UserRequest):
    try:
        # Pass the request data to the service
        user_input = {
            "text": request.text,
            "age": request.age,
            "language": request.language
        }
        
        guidance = get_divine_guidance(user_input)
        
        # Format the response
        response = DivineResponse(
            verse_sanskrit_english=guidance["verse_sanskrit_english"],
            translation=guidance["metadata"].get("meaning") if guidance["metadata"] else None,
            personalized_wisdom=guidance["personalized_wisdom"],
            reflection_question=guidance["reflection_question"],
            metadata=guidance["metadata"]
        )
        
        return response
    
    except Exception as e:
        print(f"Error in reflect endpoint: {e}")
        raise HTTPException(status_code=500, detail=str(e))
