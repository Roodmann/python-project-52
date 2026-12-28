from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import UserCreateForm, UserUpdateForm


class UserListView(ListView):
    model = User
    template_name = 'users/user_list.html'
    context_object_name = 'users'


class UserCreateView(SuccessMessageMixin, CreateView):
    model = User
    form_class = UserCreateForm
    template_name = 'users/user_create.html'
    success_url = reverse_lazy('login')
    success_message = "Пользователь успешно зарегистрирован"


class UserUpdateView(LoginRequiredMixin, UserPassesTestMixin, SuccessMessageMixin, UpdateView):
    model = User
    form_class = UserUpdateForm
    template_name = 'users/user_update.html'
    success_url = reverse_lazy('users:user_list')
    success_message = "Пользователь успешно изменен"

    def test_func(self):
        obj = self.get_object()
        return self.request.user == obj

    def handle_no_permission(self):
        messages.error(self.request, "У вас нет прав для изменения")
        return redirect('users:user_list')


class UserDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = User
    template_name = 'users/user_delete.html'
    success_url = reverse_lazy('users:user_list')

    def test_func(self):
        obj = self.get_object()
        return self.request.user == obj

    def delete(self, request, *args, **kwargs):
        messages.success(request, "Пользователь успешно удален")
        return super().delete(request, *args, **kwargs)


class CustomLoginView(SuccessMessageMixin, LoginView):
    template_name = 'users/login.html'
    success_url = reverse_lazy('index')
    
    def get_success_url(self):
        return reverse_lazy('index')
    
    def form_valid(self, form):
        messages.success(self.request, "Вы залогинены")
        return super().form_valid(form)


class CustomLogoutView(LogoutView):
    def dispatch(self, request, *args, **kwargs):
        messages.info(request, "Вы разлогинены")
        return super().dispatch(request, *args, **kwargs)
# Create your views here.
