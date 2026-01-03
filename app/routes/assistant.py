from fastapi import APIRouter
from app.models.user_models import UserHealthInput
from app.logic.first_aid import get_first_aid

router = APIRouter()

@router.post("/first-aid")
def first_aid_response(data: UserHealthInput):
    advice = get_first_aid(data)

    return {
        "status": "success",
        "advice": advice
    }
