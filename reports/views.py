from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponse
from django.views.generic import TemplateView

from tracking.models import Trip


class ReportsView(LoginRequiredMixin, TemplateView):
    template_name = 'reports/reports.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['trips'] = Trip.objects.select_related('bus', 'user').order_by('-date')
        return context


def export_pdf(request):
    from reportlab.lib.pagesizes import letter
    from reportlab.pdfgen import canvas

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="report.pdf"'
    p = canvas.Canvas(response, pagesize=letter)
    p.drawString(100, 800, 'Smart Bus Tracking Report')
    p.drawString(100, 780, 'Generated from Django app')
    p.showPage()
    p.save()
    return response


def export_excel(request):
    from openpyxl import Workbook

    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument/spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="report.xlsx"'
    wb = Workbook()
    ws = wb.active
    ws.title = 'Trips'
    ws.append(['User', 'Bus', 'Date', 'Distance', 'Duration'])
    for trip in Trip.objects.select_related('bus', 'user').all():
        ws.append([trip.user.username, trip.bus.bus_number, trip.date, trip.distance, trip.duration])
    wb.save(response)
    return response
