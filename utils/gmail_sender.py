import base64

from email.mime.text import MIMEText


from email.mime.text import MIMEText
import base64

def create_message(
    sender,
    to,
    subject,
    message_text,
    in_reply_to=None
):
    message = MIMEText(message_text)

    message["to"] = to
    message["from"] = sender
    message["subject"] = subject

    if in_reply_to:
        message["In-Reply-To"] = in_reply_to
        message["References"] = in_reply_to

    raw = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    return {"raw": raw}


def send_message(
    service,
    user_id,
    message,
    thread_id=None
):
    
    body = message.copy()

    if thread_id:
        body["threadId"] = thread_id

    sent_message = (
        service.users()
        .messages()
        .send(
            userId=user_id,
            body=body
        )
        .execute()
    )

    return sent_message


