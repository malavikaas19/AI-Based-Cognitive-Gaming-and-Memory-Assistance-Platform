
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone

from .models import DailyReminder


@login_required
def reminder_dashboard(request):

    reminders = DailyReminder.objects.filter(
        user=request.user
    ).order_by('reminder_date', 'reminder_time')

    today = timezone.localdate()

    context = {
        'reminders': reminders,
        'today': today,
        'total_reminders': reminders.count(),
        'completed_reminders': reminders.filter(
            is_completed=True
        ).count(),
        'pending_reminders': reminders.filter(
            is_completed=False
        ).count(),
    }

    return render(
        request,
        'reminders/reminder_dashboard.html',
        context
    )


@login_required
def add_reminder(request):

    if request.method == 'POST':

        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        reminder_type = request.POST.get('reminder_type', 'General')
        reminder_date = request.POST.get('reminder_date')
        reminder_time = request.POST.get('reminder_time')

        valid_types = [
            'Game Practice',
            'Memory Exercise',
            'Daily Activity',
            'General'
        ]

        if not all([title, reminder_date, reminder_time]):
            messages.error(request, 'Please fill in all required fields.')
            return redirect('reminders:reminder_dashboard')

        if reminder_type not in valid_types:
            messages.error(request, 'Invalid reminder type.')
            return redirect('reminders:reminder_dashboard')

        try:
            DailyReminder.objects.create(
                user=request.user,
                title=title,
                description=description,
                reminder_type=reminder_type,
                reminder_date=reminder_date,
                reminder_time=reminder_time
            )

            messages.success(request, 'Reminder added successfully!')

        except (ValueError, TypeError):
            messages.error(request, 'Please enter a valid date and time.')

        return redirect('reminders:reminder_dashboard')

    return redirect('reminders:reminder_dashboard')


@login_required
def complete_reminder(request, reminder_id):

    if request.method == 'POST':

        reminder = get_object_or_404(
            DailyReminder,
            id=reminder_id,
            user=request.user
        )

        reminder.is_completed = not reminder.is_completed
        reminder.save(update_fields=['is_completed'])

        messages.success(request, 'Reminder status updated.')

    return redirect('reminders:reminder_dashboard')


@login_required
def delete_reminder(request, reminder_id):

    if request.method == 'POST':

        reminder = get_object_or_404(
            DailyReminder,
            id=reminder_id,
            user=request.user
        )

        reminder.delete()

        messages.success(request, 'Reminder deleted successfully.')

    return redirect('reminders:reminder_dashboard')
