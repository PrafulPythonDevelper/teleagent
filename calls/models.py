from django.db import models

class CallSession(models.Model):
    call_id = models.CharField(max_length=100, unique=True)
    from_number = models.CharField(max_length=20, blank=True, null=True)
    to_number = models.CharField(max_length=20)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.call_id


class Message(models.Model):
    session = models.ForeignKey(CallSession, on_delete=models.CASCADE)
    role = models.CharField(max_length=10)  # 'user' or 'ai'
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
