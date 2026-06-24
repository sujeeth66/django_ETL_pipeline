from django.shortcuts import render,redirect
from .forms import RegisterForm,LoginForm
from django.contrib.auth import login as auth_login, authenticate
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth.views import LoginView
# Create your views here.

class CustomLoginView(LoginView):
    template_name = "registration/login.html"   # your template(you know the default path for all projects is registration/login.html)
    authentication_form = LoginForm                # your custom form

    def get_success_url(self):
        return "/dashboard"   # or reverse("dashboard")

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect("/login")
    else:
        form = RegisterForm()
    return render(request, "registration/register.html", {'form': form})

