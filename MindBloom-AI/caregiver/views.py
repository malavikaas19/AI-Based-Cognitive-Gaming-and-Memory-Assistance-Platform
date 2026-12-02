
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db.models import Avg, Count

from .models import CaregiverConnection
from progress_tracking.models import GamePerformance


@login_required
def caregiver_dashboard(request):

    sent_requests = CaregiverConnection.objects.filter(
        caregiver=request.user
    )

    received_requests = CaregiverConnection.objects.filter(
        care_recipient=request.user
    )

    approved_connections = sent_requests.filter(
        status='Approved'
    ).count()

    context = {
        'sent_requests': sent_requests,
        'received_requests': received_requests,
        'approved_connections': approved_connections,
    }

    return render(
        request,
        'caregiver/caregiver_dashboard.html',
        context
    )


@login_required
@require_POST
def send_connection_request(request):

    username = request.POST.get('username', '').strip()

    recipient = User.objects.filter(username=username).first()

    if recipient is None:
        messages.error(request, 'User not found.')
        return redirect('caregiver:caregiver_dashboard')

    if recipient == request.user:
        messages.error(request, 'You cannot send a request to yourself.')
        return redirect('caregiver:caregiver_dashboard')

    connection, created = CaregiverConnection.objects.get_or_create(
        caregiver=request.user,
        care_recipient=recipient,
        defaults={'status': 'Pending'}
    )

    if created:
        messages.success(request, 'Connection request sent successfully.')
    else:
        messages.warning(request, 'A connection request already exists.')

    return redirect('caregiver:caregiver_dashboard')


@login_required
@require_POST
def respond_to_request(request, connection_id):

    connection = get_object_or_404(
        CaregiverConnection,
        id=connection_id,
        care_recipient=request.user,
        status='Pending'
    )

    action = request.POST.get('action')

    if action == 'approve':
        connection.status = 'Approved'
        connection.save()
        messages.success(request, 'Connection request approved.')

    elif action == 'reject':
        connection.status = 'Rejected'
        connection.save()
        messages.success(request, 'Connection request rejected.')

    else:
        messages.error(request, 'Invalid action.')

    return redirect('caregiver:caregiver_dashboard')


@login_required
def connected_user_progress(request, connection_id):

    connection = get_object_or_404(
        CaregiverConnection,
        id=connection_id,
        caregiver=request.user,
        status='Approved'
    )

    performances = GamePerformance.objects.filter(
        user=connection.care_recipient
    ).order_by('-played_at')

    summary = performances.aggregate(
        total_games=Count('id'),
        average_score=Avg('score'),
        average_accuracy=Avg('accuracy'),
        average_time=Avg('completion_time')
    )

    context = {
        'connection': connection,
        'performances': performances[:20],
        'total_games': summary['total_games'] or 0,
        'average_score': round(summary['average_score'] or 0, 2),
        'average_accuracy': round(summary['average_accuracy'] or 0, 2),
        'average_time': round(summary['average_time'] or 0, 2),
    }

    return render(
        request,
        'caregiver/connected_user_progress.html',
        context
    )
