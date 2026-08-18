
from dotenv import load_dotenv
import os
import smtplib
from email.message import EmailMessage

from langchain.agents import create_agent

load_dotenv()


def send_email(to: str, subject: str, body: str):
    """Send an email using Gmail SMTP."""

    msg = EmailMessage()

    msg["From"] = os.getenv("EMAIL_ADDRESS")
    msg["To"] = to
    msg["Subject"] = subject

    msg.set_content(body)

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()

        server.login(
            os.getenv("EMAIL_ADDRESS"),
            os.getenv("EMAIL_APP_PASSWORD")
        )

        server.send_message(msg)

    return f"Email successfully sent to {to}"


agent = create_agent(
    "gpt-5.5",
    tools=[send_email],
    system_prompt="""
    You are an email assistant.

    When the user explicitly asks to send an email,
    use the send_email tool.

    Do not send an email unless the user explicitly requests it.
    """
)

while True:
    user_query=input("Write sender email and what to send as email ")
    
    if user_query.lower() == "exit":
        break

    result = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": user_query
            }
        ]
    })


    print(result["messages"][-1].content)