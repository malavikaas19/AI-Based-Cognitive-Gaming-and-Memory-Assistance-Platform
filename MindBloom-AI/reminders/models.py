
from django.db import models
from django.contrib.auth.models import User


class DailyReminder(models.Model):

    REMINDER_TYPES = [
        ('Game Practice', 'Game Practice'),
        ('Memory Exercise', 'Memory Exercise'),
        ('Daily Activity', 'Daily Activity'),
        ('General', 'General'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='daily_reminders'
    )

    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)

    reminder_type = models.CharField(
        max_length=30,
        choices=REMINDER_TYPES,
        default='General'
    )

    reminder_date = models.DateField()
    reminder_time = models.TimeField()

    is_completed = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.user.username}"

    class Meta:
        ordering = ['reminder_date', 'reminder_time']
