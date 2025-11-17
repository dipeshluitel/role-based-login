from django.shortcuts import render
from django.contrib.auth.views import LoginView
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy

# Create your views here.
class CustomLoginView(LoginView):
    template_name = 'login.html'

    def get_success_url(self):
        user = self.request.user
        role = self.request.user.profile.role

        if role == "admin":
            return reverse_lazy("admin_dashboard")
        elif role == "organization":
            return reverse_lazy("organization_dashboard")
        elif role == "user":
            return reverse_lazy("customer_dashboard")

        return reverse_lazy("login")

@login_required
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')

@login_required
def organization_dashboard(request):
    return render(request, 'organization_dashboard.html')

@login_required
def user_dashboard(request):
    return render(request, 'user_dashboard.html')