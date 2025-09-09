from fastapi import APIRouter

router = APIRouter(prefix="/form", tags=["forms-api"])

@router.post("/personal_loan_enquiry")
async def personal_loan_enquiry():
    return "data"
