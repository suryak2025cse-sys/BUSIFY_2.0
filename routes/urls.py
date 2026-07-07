from django.urls import path

from .views import RouteCreateView, RouteDeleteView, RouteListView, RouteUpdateView

urlpatterns = [
    path('', RouteListView.as_view(), name='routes'),
    path('add/', RouteCreateView.as_view(), name='route-add'),
    path('<int:pk>/edit/', RouteUpdateView.as_view(), name='route-edit'),
    path('<int:pk>/delete/', RouteDeleteView.as_view(), name='route-delete'),
]
