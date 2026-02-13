# core/models.py
from django.db import models

class VulnerabilityReport(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)
    service_name = models.CharField(max_length=100)
    finding_details = models.TextField()
    is_resolved = models.BooleanField(default=False)
    
    class Meta:
        db_table = 'security_audit_logs' # Tabla SQL personalizada