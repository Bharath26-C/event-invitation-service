from typing import List, Optional

from pydantic import BaseModel, EmailStr


class EventEmailRequest(BaseModel):

    event_type: str

    recipients: List[EmailStr]

    name: Optional[str] = None
    guest_name: Optional[str] = None
    date: Optional[str] = None
    time: Optional[str] = None
    venue: Optional[str] = None
    organizer: Optional[str] = None

    email: Optional[EmailStr] = None
    otp: Optional[str] = None
    reset_link: Optional[str] = None
    verification_link: Optional[str] = None
    role: Optional[str] = None
    organization: Optional[str] = None
    invite_link: Optional[str] = None
    device: Optional[str] = None
    location: Optional[str] = None
    login_time: Optional[str] = None
    message: Optional[str] = None
    title: Optional[str] = None
    event_name: Optional[str] = None
    amount: Optional[str] = None
    transaction_id: Optional[str] = None
    certificate_link: Optional[str] = None
    feedback_link: Optional[str] = None
    newsletter_content: Optional[str] = None