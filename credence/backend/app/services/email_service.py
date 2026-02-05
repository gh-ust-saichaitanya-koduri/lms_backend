import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

class EmailService:
    @staticmethod
    def send_account_approval_email(to_email: str, customer_name: str, account_no: str, ifsc: str):
        """
        Sends an account approval email using SendGrid (HTTP) to bypass SMTP blocks.
        """

        SENDGRID_API_KEY = os.getenv("SENDGRID_API_KEY")
        MAIL_FROM = os.getenv("MAIL_FROM") 

        if not SENDGRID_API_KEY or not MAIL_FROM:
            print("⚠️ Email not sent: SendGrid credentials missing in .env")
            return


        subject = "Account Approved - Welcome to CREDENCE BANK!!🏦"
        content_text = f"""
        Hello {customer_name},

        Congratulations! Your bank account has been successfully approved.

        Here are your account details:
        --------------------------------------------------
        Account Number : {account_no}
        IFSC Code      : {ifsc}
        --------------------------------------------------

        You can now log in to your dashboard to view more details.

        Best regards,
        Banking Team
        """

        message = Mail(
            from_email=MAIL_FROM,
            to_emails=to_email,
            subject=subject,
            plain_text_content=content_text
        )


        try:
            print(f"🚀 Connecting to SendGrid to email {to_email}...")
            sg = SendGridAPIClient(SENDGRID_API_KEY)
            response = sg.send(message)

            if response.status_code == 202:
                print(f"✅ Email sent successfully! Status: {response.status_code}")
            else:
                print(f"⚠️ Email sent but returned unexpected status: {response.status_code}")

        except Exception as e:
            print("❌ SendGrid Error:", str(e))
            if hasattr(e, 'body'):
                print("Error Body:", e.body)
