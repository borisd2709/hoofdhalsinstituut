from django.db import models

# Create your models here.
class Intake(models.Model):

    patient_name = models.CharField(
        max_length=100
    )

    tinnitus_changes_jaw = models.BooleanField()

    clenching = models.IntegerField()

    neck_pain = models.IntegerField()

    stress_score = models.IntegerField()

