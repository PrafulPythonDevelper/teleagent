from django.conf import settings
from twilio.rest import Client

def initiate_call(to_number):
    client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)

    call = client.calls.create(
        to=to_number,
        from_=settings.TWILIO_CALLER_ID,
        url=f"{settings.PUBLIC_WEBHOOK_URL}/api/call/webhook/"
    )
    return call.sid
