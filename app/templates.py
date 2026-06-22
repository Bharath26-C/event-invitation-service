EVENT_TEMPLATES = {
    "birthday": {
        "subject": "Birthday Invitation for {name}",
        "body": """
Hello {guest_name},

You are invited to celebrate {name}'s birthday.

Date: {date}
Time: {time}
Venue: {venue}

Organizer: {organizer}
"""
    },

    "meeting": {
        "subject": "Meeting Invitation - {name}",
        "body": """
Hello {guest_name},

You are invited to attend the meeting '{name}'.

Date: {date}
Time: {time}
Venue: {venue}

Organizer: {organizer}
"""
    },

    "webinar": {
        "subject": "Webinar Invitation - {name}",
        "body": """
Hello {guest_name},

You are invited to join webinar '{name}'.

Date: {date}
Time: {time}

Host: {organizer}
"""
    },

    "wedding": {
        "subject": "Wedding Invitation - {name}",
        "body": """
Dear {guest_name},

You are cordially invited to the wedding of {name}.

Date: {date}
Time: {time}
Venue: {venue}

Hosted by: {organizer}
"""
    }
}