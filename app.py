import smtplib

def send_emails():
    sender_email = "rjunaid7511@gmail.com"
    app_password = "cffrnnjmopvigmjm"

    receivers = [
        "rjunaid7511@gmail.com","python22@gmail.com"   # test with your own email first
    ]

    subject = "Internship Task - Email Automation"
    body = """Hello,

This email is sent using my Python Email Automation System.

This project demonstrates sending emails to multiple users using SMTP.

Regards,
Muhammad Junaid."""

    message = f"Subject: {subject}\n\n{body}"

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, app_password)

        for email in receivers:
            server.sendmail(sender_email, email, message)
            print(f"Email sent to {email}")

        print("All emails sent successfully!")

    except Exception as e:
        print("Error:", e)

    finally:
        server.quit()

send_emails()