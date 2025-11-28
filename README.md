# TeleAgent – Voice AI Calling System

TeleAgent is a Django-based voice calling system that uses Twilio to make outbound calls, capture speech input, generate mock AI responses, and store complete conversation history.



## 📌 Features

- Outbound call initiation using Twilio
- Speech input using Twilio <Gather>
- Mock AI responses
- SQLite database storage
- REST APIs for calling & history
- Ngrok support for local webhook testing



## 🚀 Setup Instructions

### 1. Clone the project
git clone <your-github-repo-url>
cd teleagent


### 2. Install required dependencies
(Direct installation without virtual environment)
pip install -r requirements.txt


### 3. Create your `.env` file  
(Important: `.env` is not uploaded to GitHub)

TWILIO_ACCOUNT_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
TWILIO_PHONE_NUMBER=your_twilio_number
NGROK_URL=https://your-ngrok-url.ngrok-free.dev

AI_PROVIDER=mock


### 4. Run migrations
python manage.py migrate

### 5. Start the Django server

### 6. Start Ngrok for webhook
ngrok http 8000
Copy the ngrok forwarding URL into your `.env`.



## 📞 API Endpoints

### 1. Initiate a call
POST /api/call/initiate/
{
"to": "+91XXXXXXXXXX"
}

### 2. Twilio Webhook  
(Automatically triggered during call)
POST /api/call/webhook/?call_id=<uuid>


### 3. Fetch call history
GET /api/call/history/<call_id>/



## 🧪 Testing Steps

1. Start Django server and Ngrok  
2. Hit the `/initiate` API using Postman  
3. Receive the Twilio call  
4. Speak → AI replies using Mock AI  
5. Check conversation log through `/history/<call_id>/`  



## 📁 Project Structure

teleagent/
│── calls/
│── teleagent/
│── manage.py
│── requirements.txt
│── README.md
│── .env.example
│── .gitignore




## ⚠️Important Notes

- Twilio free accounts can call **only verified numbers**
- Mock AI can be replaced with OpenAI/Gemini if needed


