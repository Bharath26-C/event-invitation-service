# Event Invitation Service

A FastAPI-based REST API that sends event invitation emails using predefined templates.

## Features

* Birthday invitations
* Meeting invitations
* Webinar invitations
* Wedding invitations
* SMTP email sending using FastAPI-Mail
* Environment variable configuration
* Swagger UI documentation

## Installation

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python -m uvicorn app.main:app --reload
```

## API Endpoints

### GET /event-types

Returns all supported event types.

### POST /send-invite

Sends invitation emails using the selected template.

## Supported Event Types

* birthday
* meeting
* webinar
* wedding
