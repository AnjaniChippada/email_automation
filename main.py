import smtplib
from email.message import EmailMessage
from config import SENDER_EMAIL, APP_PASSWORD, RECEIVER_EMAIL


def send_email():
    msg = EmailMessage()
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL
    msg["Subject"] = "Python Email Automation mini project"
    msg.set_content("Hi Abdul Kalam🚀")

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(SENDER_EMAIL, APP_PASSWORD)
            server.send_message(msg)
        print("✅ Email sent successfully")

    except Exception as e:
        print("❌ Failed to send email")
        print(e)


if __name__ == "__main__":
    send_email()
