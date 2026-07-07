from django.urls import path

from .views import ReportsView, export_excel, export_pdf

urlpatterns = [
    path('', ReportsView.as_view(), name='reports'),
    path('pdf/', export_pdf, name='export-pdf'),
    path('excel/', export_excel, name='export-excel'),
]
