
from django.db import models
from django.contrib.auth.models import User


class CaregiverConnection(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    caregiver = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='caregiver_connections'
    )

    care_recipient = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='caregiver_requests'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        constraints = [
            models.UniqueConstraint(
                fields=['caregiver', 'care_recipient'],
                name='unique_caregiver_connection'
            )
        ]

    def __str__(self):
        return (
            f"{self.caregiver.username} → "
            f"{self.care_recipient.username} ({self.status})"
        )
