from typing import List, Literal

from pydantic import BaseModel, EmailStr


class EventEmailRequest(BaseModel):

    event_type: Literal[
        "birthday",
        "meeting",
        "webinar",
        "wedding"
    ]

    recipients: List[EmailStr]

    guest_name: str
    name: str
    date: str
    time: str
    venue: str
    organizer: str