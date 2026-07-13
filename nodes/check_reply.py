from utils.gmail_service import get_gmail_service

MY_EMAIL = "dhanushboyapati007@gmail.com"

def check_reply(state):

    service = get_gmail_service()

    thread = (
        service.users()
        .threads()
        .get(
            userId="me",
            id=state["gmail_thread_id"]
        )
        .execute()
    )

    messages = thread["messages"]

    replied = False

    for msg in messages:

        headers = msg["payload"]["headers"]

        sender = ""

        for header in headers:
            if header["name"] == "From":
                sender = header["value"]
                break

        sender = sender.lower()

        # Ignore emails sent by you
        if MY_EMAIL not in sender:

            # Ignore Gmail bounce messages
            if "mailer-daemon" not in sender:
                replied = True
                break

    return {
        "replied": replied
    }