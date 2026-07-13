from utils.gmail_service import get_gmail_service
from utils.gmail_sender import create_message
from utils.gmail_sender import send_message


def send_followup(state):

    service = get_gmail_service()

    message = create_message(
    sender="me",
    to=state["email"],
    subject=state["followup_subject"],
    message_text=state["followup_body"],
    in_reply_to=state["gmail_message_id"]
)
   
    gmail_response_follow_up = send_message(
    service,
    "me",
    message,
    thread_id=state["gmail_thread_id"]
    )

    return {
        "followup_sent": True,
        "gmail_message_id": gmail_response_follow_up["id"],
        "gmail_thread_id": gmail_response_follow_up["threadId"]
    }


