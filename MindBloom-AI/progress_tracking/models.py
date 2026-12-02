
from django.db import models
from django.contrib.auth.models import User


class GamePerformance(models.Model):

    DIFFICULTY_CHOICES = [
        ('Easy', 'Easy'),
        ('Medium', 'Medium'),
        ('Hard', 'Hard'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='game_performances'
    )

    game_name = models.CharField(max_length=100)

    score = models.FloatField(default=0)

    accuracy = models.FloatField(default=0)

    completion_time = models.FloatField(
        help_text="Time taken in seconds"
    )

    attempts = models.PositiveIntegerField(default=1)

    difficulty = models.CharField(
        max_length=10,
        choices=DIFFICULTY_CHOICES,
        default='Easy'
    )

    played_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.game_name}"

    class Meta:
        ordering = ['-played_at']


class PatientProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='patient_profile'
    )

    profile_picture = models.ImageField(
        upload_to='profile_pictures/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"
