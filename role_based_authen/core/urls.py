from django.urls import path
from . import views

urlpatterns = [
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('organization-dashboard', views.organization_dashboard, name='organization_dashboard'),
    path('user-dashboard', views.user_dashboard, name='user_dashboard'),
]