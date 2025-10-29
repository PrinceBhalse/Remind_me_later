from django.db import models

class Reminder(models.Model):
    REMINDER_CHOICES = [
        ('sms', 'SMS'),
        ('email', 'Email'),
    ]

    message = models.TextField()
    date = models.DateField()
    time = models.TimeField()
    reminder_type = models.CharField(max_length=10, choices=REMINDER_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.reminder_type.upper()} reminder on {self.date} at {self.time}"
