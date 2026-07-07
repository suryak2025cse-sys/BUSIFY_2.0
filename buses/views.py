from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import BusForm, DriverForm
from .models import Bus, Driver


class DriverListView(LoginRequiredMixin, ListView):
    model = Driver
    template_name = 'buses/drivers.html'
    context_object_name = 'drivers'


class DriverCreateView(LoginRequiredMixin, CreateView):
    model = Driver
    form_class = DriverForm
    template_name = 'buses/driver_form.html'
    success_url = reverse_lazy('drivers')


class DriverUpdateView(LoginRequiredMixin, UpdateView):
    model = Driver
    form_class = DriverForm
    template_name = 'buses/driver_form.html'
    success_url = reverse_lazy('drivers')


class DriverDeleteView(LoginRequiredMixin, DeleteView):
    model = Driver
    template_name = 'buses/driver_confirm_delete.html'
    success_url = reverse_lazy('drivers')


class BusListView(LoginRequiredMixin, ListView):
    model = Bus
    template_name = 'buses/buses.html'
    context_object_name = 'buses'


class BusCreateView(LoginRequiredMixin, CreateView):
    model = Bus
    form_class = BusForm
    template_name = 'buses/bus_form.html'
    success_url = reverse_lazy('buses')


class BusUpdateView(LoginRequiredMixin, UpdateView):
    model = Bus
    form_class = BusForm
    template_name = 'buses/bus_form.html'
    success_url = reverse_lazy('buses')


class BusDeleteView(LoginRequiredMixin, DeleteView):
    model = Bus
    template_name = 'buses/bus_confirm_delete.html'
    success_url = reverse_lazy('buses')


class BusDetailView(LoginRequiredMixin, DetailView):
    model = Bus
    template_name = 'buses/bus_detail.html'
    context_object_name = 'bus'
