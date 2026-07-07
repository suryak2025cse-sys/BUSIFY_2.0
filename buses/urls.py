from django.urls import path

from .views import BusCreateView, BusDeleteView, BusDetailView, BusListView, BusUpdateView, DriverCreateView, DriverDeleteView, DriverListView, DriverUpdateView

urlpatterns = [
    path('drivers/', DriverListView.as_view(), name='drivers'),
    path('drivers/add/', DriverCreateView.as_view(), name='driver-add'),
    path('drivers/<int:pk>/edit/', DriverUpdateView.as_view(), name='driver-edit'),
    path('drivers/<int:pk>/delete/', DriverDeleteView.as_view(), name='driver-delete'),
    path('buses/', BusListView.as_view(), name='buses'),
    path('buses/add/', BusCreateView.as_view(), name='bus-add'),
    path('buses/<int:pk>/', BusDetailView.as_view(), name='bus-detail'),
    path('buses/<int:pk>/edit/', BusUpdateView.as_view(), name='bus-edit'),
    path('buses/<int:pk>/delete/', BusDeleteView.as_view(), name='bus-delete'),
]
