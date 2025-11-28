from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# ✅ SECURITY SETTINGS
SECRET_KEY = "replace_this_with_any_random_secret"
DEBUG = True
ALLOWED_HOSTS = ["*"]  # allow all during development

# ✅ INSTALLED APPS
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "calls",  # our app
]

# ✅ MIDDLEWARE
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# ✅ URL & WSGI CONFIG
ROOT_URLCONF = "teleagent.urls"
WSGI_APPLICATION = "teleagent.wsgi.application"

# ✅ DATABASE (SQLite default)
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
        
    }
}

# ✅ TEMPLATES (Admin fix)
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],  # add template folders later if needed
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# ✅ TIME & LANGUAGE
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_TZ = True

# ✅ STATIC FILES
STATIC_URL = "static/"

# ✅ FIX WARNING — DEFAULT PRIMARY KEY TYPE
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ✅ Twilio & AI Config — No .env needed
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_CALLER_ID = os.getenv("TWILIO_CALLER_ID")
# ✅ Public ngrok URL — replace with your live ngrok Forwarding URL
PUBLIC_WEBHOOK_URL = os.getenv("PUBLIC_WEBHOOK_URL")

# ✅ AI Key (Optional — remove if using mock AI)
OPENAI_API_KEY = "sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
