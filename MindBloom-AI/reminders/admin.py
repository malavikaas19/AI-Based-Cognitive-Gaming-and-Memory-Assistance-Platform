
from django.contrib import admin
from .models import DailyReminder


@admin.register(DailyReminder)
class DailyReminderAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'user',
        'reminder_type',
        'reminder_date',
        'reminder_time',
        'is_completed',
    )

    list_filter = (
        'reminder_type',
        'is_completed',
        'reminder_date',
    )

    search_fields = (
        'title',
        'user__username',
    )

    list_editable = ('is_completed',)
