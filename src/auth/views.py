
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth.models import User


class UserCreationViews(CreateView):
    template_name = "registration/signup.html"
    model = User
    form_class = UserCreationForm
    success_url = reverse_lazy("login")
