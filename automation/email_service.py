import os
import smtplib
from email.message import EmailMessage
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()


class EmailService:

    def __init__(self):

        self.email = os.getenv(
            "EMAIL_ADDRESS"
        )

        self.password = os.getenv(
            "EMAIL_PASSWORD"
        )

        self.smtp_server = os.getenv(
            "SMTP_SERVER",
            "smtp.gmail.com"
        )

        self.smtp_port = int(
            os.getenv(
                "SMTP_PORT",
                587
            )
        )

    def send_email(
        self,
        recipient,
        subject,
        message
    ):
        try:

            email = EmailMessage()

            email["From"] = self.email
            email["To"] = recipient
            email["Subject"] = subject

            email.set_content(message)

            with smtplib.SMTP(
                self.smtp_server,
                self.smtp_port
            ) as server:

                server.starttls()

                server.login(
                    self.email,
                    self.password
                )

                server.send_message(
                    email
                )

            return {
                "success": True,
                "message": "Email sent successfully"
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e)
            }

    def send_html_email(
        self,
        recipient,
        subject,
        html_content
    ):
        try:

            msg = MIMEMultipart()

            msg["From"] = self.email
            msg["To"] = recipient
            msg["Subject"] = subject

            msg.attach(
                MIMEText(
                    html_content,
                    "html"
                )
            )

            with smtplib.SMTP(
                self.smtp_server,
                self.smtp_port
            ) as server:

                server.starttls()

                server.login(
                    self.email,
                    self.password
                )

                server.send_message(msg)

            return {
                "success": True
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e)
            }

    def send_attachment(
        self,
        recipient,
        subject,
        body,
        file_path
    ):
        try:

            msg = EmailMessage()

            msg["From"] = self.email
            msg["To"] = recipient
            msg["Subject"] = subject

            msg.set_content(body)

            with open(
                file_path,
                "rb"
            ) as f:

                file_data = f.read()

                file_name = os.path.basename(
                    file_path
                )

            msg.add_attachment(
                file_data,
                maintype="application",
                subtype="octet-stream",
                filename=file_name
            )

            with smtplib.SMTP(
                self.smtp_server,
                self.smtp_port
            ) as server:

                server.starttls()

                server.login(
                    self.email,
                    self.password
                )

                server.send_message(msg)

            return {
                "success": True
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e)
            }