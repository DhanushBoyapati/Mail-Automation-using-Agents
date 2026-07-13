
from typing import TypedDict

class SalesState(TypedDict, total=False):

    name: str
    email: str
    company: str
    title: str

    company_research: str

    email_subject: str
    email_body: str

    email_sent: bool

    gmail_message_id: str
    gmail_thread_id: str

    replied: bool
    followup_subject: str
    followup_body: str
    followup_sent: bool
    followup_message_id: str

