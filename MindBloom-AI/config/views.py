
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import login
from django import forms
from django.contrib.auth.models import User


# MINDBLOOM AI HOMEPAGE
def home(request):
    return render(request, 'home.html')


# PATIENT REGISTRATION
def register(request):

    if request.user.is_authenticated:
        return redirect('/ai-dashboard/')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            messages.success(
                request,
                'Your account has been created successfully!'
            )

            return redirect('/ai-dashboard/')

    else:
        form = UserCreationForm()

    return render(
        request,
        'registration/register.html',
        {'form': form}
    )


# PROFILE EDIT FORM
class ProfileForm(forms.ModelForm):

    class Meta:
        model = User

        fields = [
            'first_name',
            'last_name',
            'email'
        ]

        widgets = {
            'first_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'First name'
                }
            ),

            'last_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Last name'
                }
            ),

            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Email address'
                }
            ),
        }


# EDIT PROFILE PAGE
@login_required
def edit_profile(request):

    if request.method == 'POST':

        form = ProfileForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Your profile was updated successfully!'
            )

            return redirect('edit_profile')

    else:

        form = ProfileForm(
            instance=request.user
        )

    return render(
        request,
        'account/edit_profile.html',
        {
            'form': form
        }
    )
