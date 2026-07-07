from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.views.generic import TemplateView

from buses.models import Bus
from tracking.models import Schedule, Tracking, Trip


class AnalyticsView(LoginRequiredMixin, TemplateView):
    template_name = 'analytics/analytics.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['daily_passengers'] = Trip.objects.count()
        context['monthly_trips'] = Trip.objects.count()
        context['bus_utilization'] = [
            {'name': bus.bus_number, 'value': bus.trips.count()} for bus in Bus.objects.all()
        ]
        context['route_popularity'] = [
            {'name': f"{schedule.route.source} -> {schedule.route.destination}", 'value': schedule.id}
            for schedule in Schedule.objects.select_related('route').all()
        ]
        context['tracking_points'] = Tracking.objects.order_by('-timestamp')[:10]
        return context


def analytics_page(request):
    return render(request, 'analytics/analytics.html', {})
