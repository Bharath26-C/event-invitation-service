from fastapi import FastAPI, HTTPException

from fastapi_mail import FastMail
from fastapi_mail import MessageSchema

from app.schemas import EventEmailRequest
from app.templates import EVENT_TEMPLATES
from app.email_config import conf
from app.utils import get_missing_fields

app = FastAPI(
    title="Templated Email Notification Service"
)


@app.get("/")
def home():
    return {
        "message": "Event Invitation Service Running"
    }


@app.get("/event-types")
def get_event_types():

    return {
        "supported_event_types":
        list(EVENT_TEMPLATES.keys())
    }


@app.post("/send-invite")
async def send_invite(
    request: EventEmailRequest
):

    template = EVENT_TEMPLATES.get(
        request.event_type
    )

    if not template:

        raise HTTPException(
            status_code=400,
            detail="Invalid event type"
        )

    data = request.model_dump()

    missing = get_missing_fields(
        template["subject"] +
        template["body"],
        data
    )

    if missing:

        raise HTTPException(
            status_code=400,
            detail=f"Missing fields: {missing}"
        )

    subject = template["subject"].format(
        **data
    )

    body = template["body"].format(
        **data
    )

    message = MessageSchema(
        subject=subject,
        recipients=request.recipients,
        body=body,
        subtype="plain"
    )

    try:

        fm = FastMail(conf)

        await fm.send_message(message)

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Email sending failed: {str(e)}"
        )

    return {
        "success": True,
        "message": "Email sent successfully"
    }