from django.urls import path
from . import views

urlpatterns = [
    path("initiate/", views.initiate, name="initiate"),
    path("webhook/", views.webhook, name="webhook"),
    path("history/<call_id>/", views.history, name="history"),
]
