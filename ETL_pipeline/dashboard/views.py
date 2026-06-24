from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def dashboard(request):
    user = request.user
    if user.groups.filter(name="staff").exists():
        return render(request, "dashboard/staff_dashboard.html")
    else:
        return render(request, "dashboard/customer_dashboard.html")

def staff_dashboard(request):
    return render(request, 'dashboard/staff_dashboard.html')