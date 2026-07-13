from utils.gmail_service import get_gmail_service
from utils.gmail_sender import create_message
from utils.gmail_sender import send_message


def send_email(state):

    service = get_gmail_service()

    message = create_message(
        sender="me",
        to=state["email"],
        subject=state["email_subject"],
        message_text=state["email_body"]
    )

    gmail_response = send_message(
        service,
        "me",
        message
    )

    return {
        "email_sent": True,
        "gmail_message_id": gmail_response["id"],
        "gmail_thread_id": gmail_response["threadId"]
    }