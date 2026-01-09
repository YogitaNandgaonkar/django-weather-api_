from django.db import models

class ClimateData(models.Model):
    year = models.IntegerField()
    month = models.CharField(max_length=10)
    value = models.FloatField(null=True, blank=True)
    parameter = models.CharField(max_length=10)
    region = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.region} {self.parameter} {self.year} {self.month}"
