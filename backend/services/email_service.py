
import smtplib
from email.message import EmailMessage

def send_email(receiver_email, pdf_data):

    msg = EmailMessage()
    msg["Subject"] = "🚨 Disaster Alert Report"
    msg["From"] = "samkr2340005@gmail.com"
    msg["To"] = receiver_email

    msg.set_content("A disaster has been detected. Report attached.")

    msg.add_attachment(
        pdf_data,
        maintype="application",
        subtype="pdf",
        filename="disaster_report.pdf"
    )

    with smtplib.SMTP_SSL("smtp.gmail.com",465) as smtp:
        smtp.login("samkr2340005@gmail.com","lpnskizyykatuhfr")
        smtp.send_message(msg)
