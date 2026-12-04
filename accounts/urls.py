from django.urls import path
from . import views


urlpatterns = [
    path('login/', views.user_login, name='login'),

    path('logout/', views.user_logout, name='logout'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path(
        'lecturer/',
        views.lecturer_dashboard,
        name='lecturer_dashboard'
    ),
    path('profile/', views.profile, name='profile'),
    path('register/', views.register, name='register'),
    path(
    'requests/create/',
    views.create_request,
    name='create_request'
),

path(
    'requests/my/',
    views.my_requests,
    name='my_requests'
),

path(
    'requests/lecturer/',
    views.lecturer_requests,
    name='lecturer_requests'
),

path(
    'requests/<int:request_id>/review/',
    views.review_request,
    name='review_request'
),
]