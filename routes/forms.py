from django import forms

from .models import Route, Stop


class RouteForm(forms.ModelForm):
    class Meta:
        model = Route
        fields = ['source', 'destination', 'distance', 'description']


class StopForm(forms.ModelForm):
    class Meta:
        model = Stop
        fields = ['stop_name', 'latitude', 'longitude']
