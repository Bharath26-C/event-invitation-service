# Event Invitation Service

A FastAPI-based email notification service that sends different types of emails using reusable templates.

## Features

- Send emails using FastAPI Mail
- Dynamic email templates
- Reusable template system
- Placeholder validation
- SMTP configuration using environment variables
- Swagger API documentation
- Multiple email notification types

## Supported Email Templates

### Authentication

- Welcome Email
- Email Verification
- OTP Verification
- Password Reset
- Password Updated
- Account Created
- Account Activated
- Account Deactivated
- Account Locked
- Account Unlocked
- Account Deleted
- Login Alert

### Organization

- Organization Created
- Organization Invitation
- Invitation Accepted
- Invitation Rejected
- Role Assigned
- Role Updated

### Event Notifications

- Birthday Invitation
- Meeting Invitation
- Webinar Invitation
- Wedding Invitation
- Event Invitation
- Event Reminder
- Event Updated
- Event Cancelled
- Registration Success

### Payment

- Payment Successful
- Payment Failed

### Others

- Certificate Ready
- Feedback Request
- Newsletter
- Generic Notification

---

## Tech Stack

- Python 3.x
- FastAPI
- FastAPI-Mail
- Pydantic
- Uvicorn

---

## Project Structure

```
event-invitation-service/
│
├── app/
│   ├── email_config.py
│   ├── main.py
│   ├── schemas.py
│   ├── templates.py
│   └── utils.py
│
├── .env
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Move into the project

```bash
cd event-invitation-service
```

Create a virtual environment

```bash
python -m venv venv
```

Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file

```
MAIL_USERNAME=your_email@gmail.com
MAIL_PASSWORD=your_password
MAIL_FROM=your_email@gmail.com
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_STARTTLS=True
MAIL_SSL_TLS=False
```

---

## Run the Application

```bash
uvicorn app.main:app --reload
```

Server

```
http://127.0.0.1:8000
```

Swagger

```
http://127.0.0.1:8000/docs
```

---

## Available APIs

### GET /

Health Check

### GET /event-types

Returns all available email template names.

### POST /send-invite

Sends an email using the selected template.

---

## Validation

The application automatically validates required placeholders before sending emails.

Example

If the selected template contains

```
{name}
{otp}
```

Both fields must be provided in the request body.

---

## Testing

Successfully tested

- Welcome Email
- OTP
- Password Reset
- Password Updated
- Login Alert
- Organization Invitation
- Event Reminder
- Event Invitation

