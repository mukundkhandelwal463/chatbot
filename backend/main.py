from fastapi import FastAPI
from pydantic import BaseModel
from ai_service import extract_booking
from assign_helper import assign_helper
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

app = FastAPI(title="Smart Helper Auto Assignment API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Allowed services safety layer
ALLOWED_SERVICES = ["plumbing", "cleaning", "electrician", "cooking"]

class Message(BaseModel):
    message: str

@app.post("/book")
async def book_service(data: Message):

    # Step 1: AI extracts booking
    ai_data = extract_booking(data.message)

    if "error" in ai_data:
        return {
            "status": "invalid_request",
            "message": "Only home service booking supported"
        }

    # Step 2: Validate service
    if ai_data["service"] not in ALLOWED_SERVICES:
        return {
            "status": "unsupported_service",
            "service": ai_data["service"]
        }

    # Step 3: Assign helper
    assignment = assign_helper(ai_data["service"])

    if not assignment:
        return {
            "status": "no_helper_available",
            "service": ai_data["service"]
        }

    # Step 4: Final response
    return {
        "status": "confirmed",
        "booking_details": ai_data,
        "helper_details": assignment,
        "timestamp": datetime.now().strftime("%H:%M:%S")
    }
