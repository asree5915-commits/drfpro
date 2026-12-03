from django.db.models.signals import post_save
from rest_framework.authtoken.admin import User

from django.dispatch import receiver
from django.core.mail import send_mail

import os
from twilio.rest import Client

@receiver(post_save,sender=User)
def send_notification(sender,instance,created,**kwargs):
    if created:
        print("hello")
        send_mail(
            "Registration Confirmation",
            """
            Hello, your account has been created successfully.
            Thank you for registering with our custom authentication API.
            """,
            "asree5915@gmail.com",
            [instance.email],
            fail_silently=False
        )

        # Download the helper library from https://www.twilio.com/docs/python/install


        # Find your Account SID and Auth Token at twilio.com/console
        # and set the environment variables. See http://twil.io/secure
        # account_sid = os.environ["TWILIO_ACCOUNT_SID"]
        # auth_token = os.environ["TWILIO_AUTH_TOKEN"]

        import os
        from dotenv import load_dotenv
        load_dotenv()

        account_sid=os.getenv('TWILIO_ACCOUNT_SID')
        auth_token=os.getenv('TWILIO_AUTH_TOKEN')
        client = Client(account_sid, auth_token)

        message = client.messages.create(
            to="+919778089258",
            from_="+17372212163",
            body="sms_appointment_reminders",
        )

        print(message.sid)


