from datetime import date

from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import FormView, TemplateView, UpdateView

from buses.models import Bus, Driver
from routes.models import Route
from tracking.models import Notification, Schedule, Trip

from .forms import ProfileForm, RegistrationForm
from .models import Profile


class LandingPageView(TemplateView):
    template_name = 'landing.html'


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_buses'] = Bus.objects.count()
        context['active_routes'] = Route.objects.count()
        context['drivers'] = Driver.objects.count()
        context['trips_today'] = Trip.objects.filter(date=date.today()).count()
        context['active_users'] = User.objects.count()
        context['recent_trips'] = Trip.objects.select_related('bus', 'user').order_by('-date')[:5]
        context['recent_notifications'] = Notification.objects.order_by('-created_at')[:5]
        context['upcoming_schedules'] = Schedule.objects.select_related('bus', 'route').order_by('departure_time')[:5]
        return context


class RegisterView(FormView):
    template_name = 'accounts/register.html'
    form_class = RegistrationForm
    success_url = reverse_lazy('dashboard')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return super().form_valid(form)


class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True


class CustomLogoutView(LogoutView):
    next_page = reverse_lazy('landing')


class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = Profile
    form_class = ProfileForm
    template_name = 'accounts/profile.html'
    success_url = reverse_lazy('profile')

    def get_object(self, queryset=None):
        return self.request.user.profile
