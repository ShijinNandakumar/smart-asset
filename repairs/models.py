from django.db import models
from assets.models import Asset

class RepairTicket(models.Model):
    STATUS_CHOICES = (
        ('open', 'Open'),
        ('progress', 'In Progress'),
        ('closed', 'Closed'),
    )

    asset = models.ForeignKey(Asset, on_delete=models.CASCADE)
    issue = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    technician = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.asset} - {self.status}"
