# models.py
from django.db import models

class SystemInfo(models.Model):
    hostname = models.CharField(max_length=100)
    ip_address = models.GenericIPAddressField()
    os = models.CharField(max_length=50)
    cpu = models.CharField(max_length=100)
    ram = models.CharField(max_length=20)
    device_type = models.CharField(max_length=20)
    status = models.CharField(max_length=10, default='active')  # Optional
    country = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    city = models.CharField(max_length=50)
    last_updated = models.DateTimeField(auto_now=True)
    # models.py
    is_active = models.BooleanField(default=True)
    city = models.CharField(max_length=100, default='Unknown')
    state = models.CharField(max_length=100, default='Unknown')
    country = models.CharField(max_length=100, default='Unknown')