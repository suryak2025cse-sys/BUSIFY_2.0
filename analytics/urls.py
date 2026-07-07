from django.urls import path

from .views import AnalyticsView, analytics_page

urlpatterns = [
    path('', AnalyticsView.as_view(), name='analytics'),
    path('page/', analytics_page, name='analytics-page'),
]
