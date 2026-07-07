from django.db import models


class Driver(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    license_number = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Bus(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('maintenance', 'Maintenance'),
        ('inactive', 'Inactive'),
    ]
    BUS_TYPE_CHOICES = [
        ('standard', 'Standard'),
        ('ac', 'AC'),
        ('luxury', 'Luxury'),
    ]

    bus_number = models.CharField(max_length=20, unique=True)
    bus_name = models.CharField(max_length=100)
    capacity = models.PositiveIntegerField(default=40)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    bus_type = models.CharField(max_length=20, choices=BUS_TYPE_CHOICES, default='standard')
    driver = models.ForeignKey(Driver, on_delete=models.SET_NULL, null=True, blank=True, related_name='buses')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.bus_number} - {self.bus_name}"
