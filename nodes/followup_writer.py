from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7
)

def write_followup(state):

    
    prompt = f"""
    Write a short follow-up email.
    ...
    Return only the email body.
    """

    response = llm.invoke(prompt)

    return {
        "followup_subject":
            f"Following up - {state['company']}",

        "followup_body":
            response.content
    }