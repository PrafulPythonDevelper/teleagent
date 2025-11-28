'''import uuid
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.conf import settings
from twilio.rest import Client
from twilio.twiml.voice_response import VoiceResponse
from .models import CallSession, Message

# ----- Mock AI -----
def generate_ai_reply(user_message):
    if not user_message:
        return "Hello! How can I help you today?"
    return f"AI says: I heard you say '{user_message}'"

# ----- Initiate call -----
@api_view(['POST'])
def initiate(request):
    """Start outbound call & create CallSession"""
    to_number = request.data.get("to")
    if not to_number:
        return Response({"error": "Missing 'to' phone number"}, status=400)

    call_id = str(uuid.uuid4())
    # FIX: Add from_number
    CallSession.objects.create(
        call_id=call_id,
        from_number=settings.TWILIO_CALLER_ID,
        to_number=to_number
    )

    client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)

    twilio_call = client.calls.create(
        to=to_number,
        from_=settings.TWILIO_CALLER_ID,
        url=f"{settings.PUBLIC_WEBHOOK_URL}/api/call/webhook/?call_id={call_id}"
    )

    return Response({
        "message": "Call initiated",
        "call_id": call_id,
        "twilio_sid": twilio_call.sid
    })

# ----- Twilio webhook -----
@api_view(['POST'])
def webhook(request):
    """Twilio webhook for voice interaction"""
    call_id = request.GET.get("call_id")
    user_text = request.POST.get("SpeechResult", "")
    digits = request.POST.get("Digits", "")

    session = CallSession.objects.get(call_id=call_id)

    # If user pressed a key → end call
    if digits:
        vr = VoiceResponse()
        vr.say("Goodbye!", voice="alice")
        vr.hangup()
        return Response(str(vr), content_type="application/xml")

    # Save user message
    if user_text:
        Message.objects.create(
            session=session,
            role="user",
            content=user_text
        )

    # Generate AI reply
    ai_reply = generate_ai_reply(user_text)

    # Save AI reply
    Message.objects.create(
        session=session,
        role="ai",
        content=ai_reply
    )

    # Voice response back to Twilio
    vr = VoiceResponse()
    vr.say(ai_reply, voice="alice")
    vr.listen(timeout=5)

    return Response(str(vr), content_type="application/xml")



    # Twilio Voice Response
    vr = VoiceResponse()
    if digits:
        vr.say("Goodbye!", voice="alice")
        vr.hangup()
    else:
        vr.say(ai_reply, voice="alice")
        vr.listen(timeout=5, speech_model="default")

    return Response(str(vr), content_type="application/xml")

# ----- Call history -----
@api_view(['GET'])
def history(request, call_id):
    """Return full conversation"""
    try:
        session = CallSession.objects.get(call_id=call_id)
    except CallSession.DoesNotExist:
        return Response({"error": "Invalid call ID"}, status=404)

    msgs = Message.objects.filter(session=session).order_by("timestamp")

    data = [
        {
            "sender": m.role,
            "text": m.content,
            "time": m.timestamp
        }
        for m in msgs
    ]

    return Response({"call_id": call_id, "history": data})'''
import uuid
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.conf import settings
from twilio.rest import Client
from twilio.twiml.voice_response import VoiceResponse
from .models import CallSession, Message

# ---------------- Mock AI ----------------
def generate_ai_reply(user_message):
    if not user_message:
        return "Hello! How can I help you today?"
    return f"AI says: I heard you say '{user_message}'"


# ---------------- Initiate Call ----------------
@api_view(['POST'])
def initiate(request):
    to_number = request.data.get("to")
    if not to_number:
        return Response({"error": "Missing 'to' number"}, status=400)

    call_id = str(uuid.uuid4())

    CallSession.objects.create(
        call_id=call_id,
        from_number=settings.TWILIO_CALLER_ID,
        to_number=to_number
    )

    client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)

    twilio_call = client.calls.create(
        to=to_number,
        from_=settings.TWILIO_CALLER_ID,
        url=f"{settings.PUBLIC_WEBHOOK_URL}/api/call/webhook/?call_id={call_id}"
    )

    return Response({
        "message": "Call initiated",
        "call_id": call_id,
        "twilio_sid": twilio_call.sid
    })


# ---------------- Webhook ----------------
@api_view(['POST'])
def webhook(request):
    call_id = request.GET.get("call_id")
    user_text = request.POST.get("SpeechResult", "")
    digits = request.POST.get("Digits", "")

    session = CallSession.objects.get(call_id=call_id)

    # Save user text if present
    if user_text:
        Message.objects.create(session=session, role="user", content=user_text)

    # Generate AI reply
    ai_reply = generate_ai_reply(user_text)
    Message.objects.create(session=session, role="ai", content=ai_reply)

    # Build TwiML
    vr = VoiceResponse()

    # If user pressed digits -> end call
    if digits:
        vr.say("Goodbye!", voice="alice")
        vr.hangup()
        return Response(str(vr), content_type="application/xml")

    # Speak AI reply
    vr.say(ai_reply, voice="alice")

    # Ask user to speak again (Twilio only supports Gather)
    gather = vr.gather(
        input="speech",
        speechTimeout="auto",
        action=f"{settings.PUBLIC_WEBHOOK_URL}/api/call/webhook/?call_id={call_id}",
        method="POST"
    )

    gather.say("I'm listening...")  # prompt tone

    return Response(str(vr), content_type="application/xml")



# ---------------- History ----------------
@api_view(['GET'])
def history(request, call_id):
    try:
        session = CallSession.objects.get(call_id=call_id)
    except CallSession.DoesNotExist:
        return Response({"error": "Invalid call ID"}, status=404)

    msgs = Message.objects.filter(session=session).order_by("timestamp")

    data = [
        {"sender": m.role, "text": m.content, "time": m.timestamp}
        for m in msgs
    ]

    return Response({
        "call_id": call_id,
        "history": data
    })
