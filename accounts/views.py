
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from django.shortcuts import render
from django.contrib.auth.models import Group
from django.shortcuts import redirect
from .forms import StudentRegistrationForm
from django.shortcuts import get_object_or_404
from django.utils import timezone
from internships.models import InternshipRequest
from .forms import InternshipRequestForm
from django.urls import reverse
from django.contrib.auth import get_user_model

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            messages.success(
                request,
                f"Welcome back, {user.username}!"
            )

            return redirect('dashboard')

        else:
            messages.error(
                request,
                "Invalid username or password."
            )

    else:
        form = AuthenticationForm()

    return render(
        request,
        'accounts/login.html',
        {'form': form}
    )


def user_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')


# @login_required
# def dashboard(request):
#     user = request.user

#     if user.is_superuser or user.groups.filter(name='Admin').exists():
#         return redirect('admin:index')

#     elif user.groups.filter(name='Student').exists():
#         return render(
#             request,
#             'accounts/dashboard.html',
#             {'user': user}
#         )

#     elif user.groups.filter(name='Lecturer').exists():
#         return redirect('lecturer_dashboard')

#     else:
#         raise PermissionDenied("You have not been assigned a valid role.")

@login_required
def dashboard(request):

    user = request.user

    if user.is_superuser or user.groups.filter(name='Admin').exists():

        role = 'Admin'
        dashboard_title = 'Admin Dashboard'
        dashboard_message = 'Manage users and system records.'

    elif user.groups.filter(name='Lecturer').exists():

        role = 'Lecturer'
        dashboard_title = 'Lecturer Dashboard'
        dashboard_message = 'Review and evaluate internship requests.'

    elif user.groups.filter(name='Student').exists():

        role = 'Student'
        dashboard_title = 'Student Dashboard'
        dashboard_message = 'View and manage your internship requests.'

    else:

        role = 'No Role Assigned'
        dashboard_title = 'Dashboard'
        dashboard_message = 'Please contact the administrator.'

    context = {
        'user': user,
        'role': role,
        'dashboard_title': dashboard_title,
        'dashboard_message': dashboard_message,
    }
    # Generate Admin URLs
    internship_admin_url = reverse(
        f'admin:{InternshipRequest._meta.app_label}_'
        f'{InternshipRequest._meta.model_name}_changelist'
    )

    User = get_user_model()

    user_admin_url = reverse(
        f'admin:{User._meta.app_label}_'
        f'{User._meta.model_name}_changelist'
    )

    # Context
    context = {
        'role': role,
        'dashboard_title': dashboard_title,
        'dashboard_message': dashboard_message,
        'user': user,
        'internship_admin_url': internship_admin_url,
        'user_admin_url': user_admin_url,
    }

    return render(
        request,
        'accounts/dashboard.html',
        context
    )

@login_required
def lecturer_dashboard(request):
    if not (
        request.user.groups.filter(name='Lecturer').exists()
        or request.user.is_superuser
    ):
        raise PermissionDenied

    return render(
        request,
        'accounts/lecturer_dashboard.html',
        {'user': request.user}
    )

@login_required
def profile(request):
    user = request.user

    if user.is_superuser or user.groups.filter(name='Admin').exists():
        role = 'Admin'
    elif user.groups.filter(name='Lecturer').exists():
        role = 'Lecturer'
    elif user.groups.filter(name='Student').exists():
        role = 'Student'
    else:
        role = 'No Role Assigned'

    context = {
        'user': user,
        'role': role,
    }

    return render(request, 'accounts/profile.html', context)

def register(request):

    if request.method == 'POST':

        form = StudentRegistrationForm(request.POST)

        if form.is_valid():

            user = form.save()

            student_group, created = Group.objects.get_or_create(
                name='Student'
            )

            user.groups.add(student_group)

            login(request, user)

            return redirect('dashboard')

    else:

        form = StudentRegistrationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )

@login_required
def create_request(request):

    if not request.user.groups.filter(name='Student').exists():
        raise PermissionDenied

    if request.method == 'POST':

        form = InternshipRequestForm(request.POST)

        if form.is_valid():

            internship_request = form.save(commit=False)

            internship_request.student = request.user

            internship_request.save()

            messages.success(
                request,
                "Internship request submitted successfully."
            )

            return redirect('my_requests')

    else:

        form = InternshipRequestForm()

    return render(
        request,
        'accounts/create_request.html',
        {'form': form}
    )

@login_required
def my_requests(request):

    if not request.user.groups.filter(name='Student').exists():
        raise PermissionDenied

    requests = InternshipRequest.objects.filter(
        student=request.user
    ).order_by('-created_at')

    return render(
        request,
        'accounts/my_requests.html',
        {'requests': requests}
    )

@login_required
def lecturer_requests(request):

    if not (
        request.user.groups.filter(name='Lecturer').exists()
        or request.user.is_superuser
    ):
        raise PermissionDenied

    requests = InternshipRequest.objects.all().order_by('-created_at')

    return render(
        request,
        'accounts/lecturer_requests.html',
        {'requests': requests}
    )

@login_required
def review_request(request, request_id):

    if not (
        request.user.groups.filter(name='Lecturer').exists()
        or request.user.is_superuser
    ):
        raise PermissionDenied

    if request.method != 'POST':
        raise PermissionDenied

    internship_request = get_object_or_404(
        InternshipRequest,
        id=request_id
    )

    action = request.POST.get('action')

    if action in ['Approved', 'Rejected']:

        internship_request.status = action

        internship_request.reviewed_by = request.user

        internship_request.reviewed_at = timezone.now()

        internship_request.save()

        messages.success(
            request,
            f"Request successfully {action.lower()}."
        )

    return redirect('lecturer_requests')