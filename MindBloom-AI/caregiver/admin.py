
from django.contrib import admin
from .models import CaregiverConnection


@admin.register(CaregiverConnection)
class CaregiverConnectionAdmin(admin.ModelAdmin):

    list_display = (
        'caregiver',
        'care_recipient',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'created_at',
    )

    search_fields = (
        'caregiver__username',
        'care_recipient__username',
    )

    list_editable = ('status',)
