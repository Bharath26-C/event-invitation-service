EMAIL_TEMPLATES = {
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
    },
"welcome": {
    "subject": "Welcome to LearnFlow",
    "body": """
Hello {name},

Welcome to LearnFlow!

We're excited to have you with us.

Thank you,
LearnFlow Team
"""
},
"email_verification": {
    "subject": "Verify Your Email",
    "body": """
Hello {name},

Welcome to LearnFlow!

Please verify your email by clicking the link below.

Verification Link:
{verification_link}

This link will expire in 24 hours.

Thank you,
LearnFlow Team
"""
},
"otp": {
    "subject": "Your OTP Verification Code",
    "body": """
Hello {name},

Your One-Time Password (OTP) is:

{otp}

This OTP is valid for 10 minutes.

Do not share this OTP with anyone.

Thank you,
LearnFlow Team
"""
},
"password_reset": {
    "subject": "Password Reset Request",
    "body": """
Hello {name},

We received a request to reset your password.

Click the link below to reset your password:

{reset_link}

If you didn't request this, please ignore this email.

Thank you,
LearnFlow Team
"""
},
"password_updated": {
    "subject": "Password Updated Successfully",
    "body": """
Hello {name},

Your password has been updated successfully.

If you did not perform this action, please contact support immediately.

Thank you,
LearnFlow Team
"""
},
"account_created": {
    "subject": "Account Created Successfully",
    "body": """
Hello {name},

Your account has been created successfully.

Email:
{email}

You can now log in using your credentials.

Thank you,
LearnFlow Team
"""
},
"account_activated": {
    "subject": "Account Activated",
    "body": """
Hello {name},

Your account has been activated successfully.

You can now access all features.

Thank you,
LearnFlow Team
"""
},
"account_deactivated": {
    "subject": "Account Deactivated",
    "body": """
Hello {name},

Your account has been deactivated.

If you think this was done by mistake, please contact your administrator.

Thank you,
LearnFlow Team
"""
},
"account_locked": {
    "subject": "Account Locked",
    "body": """
Hello {name},

Your account has been locked because of multiple unsuccessful login attempts.

Please contact support or wait until your account is unlocked.

Thank you,
LearnFlow Team
"""
},
"account_unlocked": {
    "subject": "Account Unlocked",
    "body": """
Hello {name},

Your account has been unlocked successfully.

You can now log in.

Thank you,
LearnFlow Team
"""
},
"account_deleted": {
    "subject": "Account Deleted",
    "body": """
Hello {name},

Your account has been deleted successfully.

We're sorry to see you go.

Thank you,
LearnFlow Team
"""
},
"login_alert": {
    "subject": "New Login Detected",
    "body": """
Hello {name},

A new login has been detected.

Device:
{device}

Location:
{location}

Login Time:
{login_time}

If this wasn't you, please reset your password immediately.

Thank you,
LearnFlow Team
"""
},
"organization_created": {
    "subject": "Organization Created Successfully",
    "body": """
Hello {name},

Your organization "{organization}" has been created successfully.

Thank you,
LearnFlow Team
"""
},
"organization_invite": {
    "subject": "Invitation to Join {organization}",
    "body": """
Hello {name},

You have been invited to join the organization:

{organization}

Role:
{role}

Invitation Link:
{invite_link}

Thank you,
LearnFlow Team
"""
},
"invite_accepted": {
    "subject": "Invitation Accepted",
    "body": """
Hello,

{name} has accepted your invitation to join the organization.

Thank you.
"""
},
"invite_rejected": {
    "subject": "Invitation Declined",
    "body": """
Hello,

{name} has declined your invitation.

Thank you.
"""
},
"role_assigned": {
    "subject": "Role Assigned Successfully",
    "body": """
Hello {name},

You have been assigned the following role:

{role}

Thank you,
LearnFlow Team
"""
},
"role_updated": {
    "subject": "Role Updated",
    "body": """
Hello {name},

Your role has been updated to:

{role}

Thank you,
LearnFlow Team
"""
},
"event_invitation": {
    "subject": "Invitation - {event_name}",
    "body": """
Hello {guest_name},

You are invited to:

{event_name}

Date:
{date}

Time:
{time}

Venue:
{venue}

Organizer:
{organizer}

We hope to see you there.
"""
},
"event_reminder": {
    "subject": "Reminder - {event_name}",
    "body": """
Hello {guest_name},

This is a reminder about the upcoming event.

Event:
{event_name}

Date:
{date}

Time:
{time}

Venue:
{venue}

See you soon!
"""
},
"event_updated": {
    "subject": "Event Updated - {event_name}",
    "body": """
Hello {guest_name},

The following event has been updated:

{event_name}

Date:
{date}

Time:
{time}

Venue:
{venue}

Please check the latest details.

Thank you.
"""
},
"event_cancelled": {
    "subject": "Event Cancelled - {event_name}",
    "body": """
Hello {guest_name},

We regret to inform you that the following event has been cancelled:

{event_name}

We apologize for the inconvenience.

Thank you.
"""
},
"registration_success": {
    "subject": "Registration Successful",
    "body": """
Hello {name},

Your registration for

{event_name}

has been completed successfully.

Thank you.
"""
},
"payment_success": {
    "subject": "Payment Successful",
    "body": """
Hello {name},

Your payment has been completed successfully.

Amount:
{amount}

Transaction ID:
{transaction_id}

Thank you.
"""
},
"payment_failed": {
    "subject": "Payment Failed",
    "body": """
Hello {name},

Unfortunately, your payment could not be processed.

Please try again.

Thank you.
"""
},
"certificate_ready": {
    "subject": "Certificate Available",
    "body": """
Hello {name},

Your certificate is ready.

Download it here:

{certificate_link}

Congratulations!
"""
},
"feedback_request": {
    "subject": "We Value Your Feedback",
    "body": """
Hello {name},

Thank you for attending.

Please share your feedback using the link below:

{feedback_link}

Thank you.
"""
},
"newsletter": {
    "subject": "Monthly Newsletter",
    "body": """
Hello {name},

{newsletter_content}

Thank you,
LearnFlow Team
"""
},
"notification": {
    "subject": "{title}",
    "body": """
Hello {name},

{message}

Thank you,
LearnFlow Team
"""
},


}
