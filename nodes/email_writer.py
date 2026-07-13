from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
load_dotenv()  

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7
)

def write_email(state):

    prompt = f"""
    Write a personalized cold email.

    Name: {state['name']}
    Title: {state['title']}
    Company: {state['company']}

    Research:
    {state['company_research']}

    Service:
    Business Analysis and AI Automation.

    Return only the short email body.
    """

    response = llm.invoke(prompt)

    return {
        "email_subject": "AI Automation for " + state["company"],
        "email_body": response.content
    }