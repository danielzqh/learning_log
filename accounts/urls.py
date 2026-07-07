"""define URL model for accounts application"""

from django.urls import path, include

from . import views

app_name = 'accounts'
urlpatterns = [
    # include default identity verification URL
    path('', include('django.contrib.auth.urls')),
    # page registration
    path('register/', views.register, name='register'),
]